"""Time full AH1 deadline vectors and exact witnesses, including model construction."""
import argparse
import csv
import hashlib
import importlib.util
import json
import math
import os
import platform
import random
import re
import sys
import time
from fractions import Fraction
from itertools import accumulate
from pathlib import Path

AH1 = Path(__file__).resolve().parents[1]
LOGICS = ('QF_LRA', 'QF_RDL')
SEED = 68014
PROFILES_SHA = '5caca69cec74101cd1b9a0bb8ff6ec51fa1aa38ee4ef4706cef3ba512afa5e1f'


def load_verifier(ah1_dir):
    source = Path(ah1_dir) / 'alternating-extrema' / 'ah1_verify.py'
    spec = importlib.util.spec_from_file_location('ah1_verify', source)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def synthetic(n, w, k, omit_last):
    """A feasible center path with k or k-1 turns and uncertain sites."""
    turns = {j * (n - 1) // (k + 1) for j in range(1, k + 1 - int(omit_last))}
    center, step = [0], -4
    for i in range(n - 1):
        if i in turns:
            step = -step
        center.append(center[-1] + step)
    rng = random.Random(SEED + n)
    box = [(t - rng.randint(3, 6), t + rng.randint(3, 6)) for t in center]
    edges = [(-d, d) for d in (rng.randint(6, 10) for _ in range(n - 1))]
    stages = []
    for r in range(k):
        c = list(accumulate((rng.randint(-1, 1) for _ in edges), initial=0))
        stages.append(((-1)**r, c, w, bool(r % 2)))
    return box, edges, stages, n - 1 - w


def cases(ah1_dir=AH1):
    """Yield (identifier, raw case) pairs without reading any reference answers."""
    cells = ([(n, 4, 3) for n in (32, 64, 128, 256, 512)]
             + [(128, w, 3) for w in (1, 8, 16)]
             + [(128, 4, k) for k in (1, 2, 5, 8)])
    for n, w, k in cells:
        for variant in ('full', 'omit'):
            yield f'{variant}-n{n}-w{w}-k{k}', synthetic(n, w, k, variant == 'omit')

    profiles = Path(ah1_dir) / 'profiles.csv'
    if hashlib.sha256(profiles.read_bytes()).hexdigest() != PROFILES_SHA:
        raise ValueError('Unexpected AH1 profiles.csv digest')
    with profiles.open(newline='', encoding='utf-8') as fp:
        eligible = [r for r in csv.DictReader(fp) if r['status'] == 'eligible']
    assert len(eligible) == 176
    for row in eligible[::11]:
        t = list(map(int, row['grid_centi_C'].split()))
        assert len(t) == 65
        box = [(v - 10, v + 10) if i % 2 == 0
               else (t[0] - 10 - 350*i, t[0] + 10 + 350*i)
               for i, v in enumerate(t)]
        p = (1, [50*i for i in range(65)], 8, False)
        r = (-1, [-75*i for i in range(65)], 4, True)
        key = f"field-{row['station']}-{row['date']}"
        yield key, (box, [(-350, 350)]*64, [p, r, p], 56)


# The logic label alone can leave the same arithmetic solver selected.
ARITH = {'QF_LRA': 6, 'QF_RDL': 2}


def prefix(r, i):
    """Whether stage r has occurred by i, both indexed from zero."""
    if r < 0:
        return 'true'
    return 'false' if i < r else f'b{r}_{i}'


def encode(case, logic):
    """Incremental joint scan over reals. All arithmetic atoms are differences."""
    box, edges, stages, H = case
    lines = ['(reset)', f'(set-logic {logic})',
             f'(set-option :smt.arith.solver {ARITH[logic]})']

    def num(x):
        return str(x) if x >= 0 else f'(- {-x})'

    def band(t, a, b):
        lines.append(f'(assert (and (<= {num(a)} {t}) (<= {t} {num(b)})))')

    for i, (a, b) in enumerate(box):
        lines.append(f'(declare-const t{i} Real)')
        band(f't{i}', a, b)
    for i, (a, b) in enumerate(edges):
        band(f'(- t{i+1} t{i})', a, b)
    for r, (s, c, w, strict) in enumerate(stages):
        op = '<' if strict else '<='
        for i in range(r, H + 1):
            hit = []
            for j in range(i + 1, i + 1 + w):
                u, v = (i, j) if s == 1 else (j, i)
                hit.append(f'({op} (- t{u} t{v}) {num(c[j] - c[i])})')
            event = f"(and {prefix(r-1, i-1)} {' '.join(hit)})"
            lines.append(f'(declare-const {prefix(r, i)} Bool)')
            lines.append(f'(assert (= {prefix(r, i)} (or {prefix(r, i-1)} {event})))')
    return '\n'.join(lines)


def rational_model(raw, n):
    """Read exactly the signed rational values from SMT-LIB get-value."""
    tokens = iter(re.findall(r'\(|\)|[^\s()]+', raw))

    def expect(token):
        if next(tokens, None) != token:
            raise ValueError(raw)

    def number():
        first = next(tokens)
        if first != '(':
            return Fraction(first)
        op = next(tokens)
        if op == '-':
            val = -number()
        elif op == '/':
            val = number() / number()
        else:
            raise ValueError(raw)
        expect(')')
        return val

    expect('(')
    vals = []
    for i in range(n):
        expect('(')
        expect(f't{i}')
        vals.append(number())
        expect(')')
    expect(')')
    if next(tokens, None) is not None:
        raise ValueError(raw)
    D = math.lcm(*(q.denominator for q in vals))
    return [q.numerator * (D // q.denominator) for q in vals], D


def solve(case, oracle, logic, timeout_ms=5000, budget_ms=15000):
    """Compute unrestricted componentwise deadlines and a jointly sharp profile."""
    deadline = time.perf_counter_ns() + budget_ms * 1_000_000
    oracle.checks = 0

    def send(script):
        return oracle.z.Z3_eval_smtlib2_string(oracle.ctx, script.encode()).decode().strip()

    def check(*literals):
        remaining = (deadline - time.perf_counter_ns()) // 1_000_000
        if remaining <= 0:
            raise TimeoutError('cumulative budget')
        limit = min(timeout_ms, remaining)
        oracle.checks += 1
        cmd = f"(check-sat-assuming ({' '.join(literals)}))" if literals else '(check-sat)'
        answer = send(f'(set-option :timeout {limit})\n' + cmd)
        if answer == 'unknown':
            reason = send('(get-info :reason-unknown)')
            if 'timeout' in reason.lower() or 'canceled' in reason.lower():
                raise TimeoutError(f'query limit {limit} ms, {reason}')
            raise RuntimeError(f'unknown {reason}')
        if answer not in ('sat', 'unsat'):
            raise RuntimeError(answer)
        return answer == 'sat'

    box, _, stages, H = case
    diagnostic = send(encode(case, logic))
    if diagnostic:
        raise RuntimeError(diagnostic)
    if not check():
        return None
    cuts, joint = [], []
    for r in range(len(stages)):
        if r > H:
            break
        missing = f'(not {prefix(r, H)})'
        if check(missing):
            joint.append(missing)
            break
        # Stage r is forced. On some feasible profile it follows the latest
        # stage r-1, so its maximum is strictly greater than that deadline.
        lo, hi = cuts[-1] if cuts else -1, H
        while hi - lo > 1:
            mid = (lo + hi) // 2
            if check(f'(not {prefix(r, mid)})'):
                lo = mid
            else:
                hi = mid
        cuts.append(hi)
        joint.append(prefix(r, hi))
        if hi > r:
            joint.append(f'(not {prefix(r, hi-1)})')
    # Never assume any previous maximizing event during the searches above.
    if not check(*joint):
        raise RuntimeError(f'No simultaneous model for {cuts}')
    terms = ' '.join(f't{i}' for i in range(len(box)))
    vals, D = rational_model(send(f'(get-value ({terms}))'), len(box))
    if time.perf_counter_ns() > deadline:
        raise TimeoutError('cumulative budget after witness extraction')
    return cuts, vals, D


def metadata(verifier, panel, oracles, args):
    cpu = platform.processor()
    cpuinfo = Path('/proc/cpuinfo')
    if cpuinfo.exists():
        cpu = next((s.partition(':')[2].strip() for s in cpuinfo.read_text().splitlines()
                    if s.startswith('model name')), cpu)
    return {
        'platform': platform.platform(), 'cpu': cpu, 'logical_cpus': os.cpu_count(),
        'affinity_count': len(os.sched_getaffinity(0)) if hasattr(os, 'sched_getaffinity') else None,
        'python': sys.version, 'numpy': verifier.np.__version__,
        'z3': oracles[LOGICS[0]].version, 'smt.arith.solver': ARITH,
        'clock': str(time.get_clock_info('perf_counter')),
        'cases': len(panel), 'rounds': args.rounds,
        'query_ms': args.query_ms, 'budget_ms': args.budget_ms,
        'seed_base': SEED, 'profiles_sha256': PROFILES_SHA,
        'panel_sha256': hashlib.sha256(json.dumps(panel, separators=(',', ':')).encode()).hexdigest(),
        'verifier_sha256': hashlib.sha256(Path(verifier.__file__).read_bytes()).hexdigest(),
        'benchmark_sha256': hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
        'warmup': 'One untimed synthetic(29, 3, 2, True) per method',
        'timing': ('One context per logic reused with reset inside each solve. '
                   'Wall time includes encoding, queries and exact model conversion. '
                   'Imports, context creation, input generation and validation excluded.'),
        'order': 'Case order within round fixed. Rotate methods left by (round0 + case0) mod 3.',
    }


def trial(key, case, rep, position, method, verifier, oracles, args):
    box, _, stages, H = case
    oracle = oracles.get(method)
    row = dict(case=key, n=len(box), w=max(s[2] for s in stages), k=len(stages), H=H,
               round=rep, position=position, method=method, status='ok', wall_ns=0,
               checks='', cuts='', denominator='', numerators='', diagnostic='')
    start = time.perf_counter_ns()
    try:
        if oracle is None:
            result = verifier.construct(case)
        else:
            result = solve(case, oracle, method, args.query_ms, args.budget_ms)
    except Exception as e:
        row['status'] = 'timeout' if isinstance(e, TimeoutError) else 'error'
        row['diagnostic'] = repr(e)
    finally:
        row['wall_ns'] = time.perf_counter_ns() - start
    if oracle:
        row['checks'] = oracle.checks
    if row['status'] == 'ok':
        if result is None:
            row['status'] = 'infeasible'
        else:
            cuts, y, D = result
            row.update(cuts=' '.join(map(str, cuts)), denominator=D, numerators=' '.join(map(str, y)))
            try:
                assert D > 0
                verifier.replay(case, result)
            except Exception as e:
                row.update(status='invalid', diagnostic=repr(e))
    return row


def campaign(verifier, panel, oracles, args):
    methods = ('greedy', *LOGICS)
    warm = synthetic(29, 3, 2, True)
    for method in methods:
        probe = trial('warmup', warm, 0, 0, method, verifier, oracles, args)
        if probe['status'] != 'ok':
            raise RuntimeError(probe)
    args.out.mkdir(parents=True, exist_ok=True)
    info = metadata(verifier, panel, oracles, args)
    with (args.out / 'smt_meta.json').open('x') as f:
        json.dump(info, f, indent=2, sort_keys=True)
        f.write('\n')
    counts = {}
    with (args.out / 'smt_runs.csv').open('x', newline='') as fp:
        writer = csv.DictWriter(fp, fieldnames=list(probe), lineterminator='\n')
        writer.writeheader()
        for rep in range(args.rounds):
            for i, (key, case) in enumerate(panel):
                j = (rep + i) % len(methods)
                order = methods[j:] + methods[:j]
                rows = [trial(key, case, rep + 1, pos, m, verifier, oracles, args)
                        for pos, m in enumerate(order, start=1)]
                ref = next(row for row in rows if row['method'] == 'greedy')
                if ref['status'] not in ('ok', 'infeasible'):
                    raise RuntimeError(ref)
                for row in rows:
                    if row['status'] in ('ok', 'infeasible') and (
                        row['status'] != ref['status'] or row['cuts'] != ref['cuts']
                    ):
                        row.update(status='mismatch', diagnostic='Disagrees with greedy output')
                    label = (row['method'], row['status'])
                    counts[label] = counts.get(label, 0) + 1
                    writer.writerow(row)
                fp.flush()
            print(f'Round {rep + 1} complete', counts, flush=True)
    if any(state not in ('ok', 'infeasible') for method, state in counts):
        raise SystemExit('Unresolved runs recorded')


def main():
    if not __debug__:
        raise RuntimeError('Assertions required for validation')
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--ah1-dir', type=Path, default=AH1)
    parser.add_argument('--out', type=Path, required=True, help='Directory for new result files')
    parser.add_argument('--rounds', type=int, default=3)
    parser.add_argument('--query-ms', type=int, default=5000)
    parser.add_argument('--budget-ms', type=int, default=15000)
    args = parser.parse_args()
    if min(args.rounds, args.query_ms, args.budget_ms) < 1:
        parser.error('rounds and limits must be positive')
    verifier = load_verifier(args.ah1_dir)
    panel = list(cases(args.ah1_dir))
    oracles = {method: verifier.Oracle() for method in LOGICS}
    try:
        campaign(verifier, panel, oracles, args)
    finally:
        for oracle in oracles.values():
            oracle.close()


if __name__ == '__main__':
    main()
