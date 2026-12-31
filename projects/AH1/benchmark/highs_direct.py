"""Untimed HiGHS diagnostic using the bundled low-level API directly.

Capture the benchmark matrix before scipy.optimize.milp is called. Check a
feasible assignment with Python integers, then solve without the assignment.
The six-site example was selected after seeing the benchmark discrepancies.
"""
import json
from unittest.mock import patch

import compare as m
from compare import _core as h
from smt_bench import synthetic


def model_data(case):
    # Stop just before the SciPy optimizer. Neither it nor its wrapper runs.
    with patch.object(m, 'milp', side_effect=StopIteration) as intercept:
        try:
            m.highs(case)
        except StopIteration:
            pass
    args, opts = intercept.call_args
    assert opts['integrality'] == 1
    return args[0], opts['bounds'], opts['constraints']


def integer(t):
    assert abs(t) < 2**53 and int(t) == t
    return int(t)


def check_assignment(case, cost, bounds, constraints):
    cuts, y, D = m.V.construct(case)
    m.V.replay(case, (cuts, y, D))
    H = case[-1]
    # Unit-cost columns encode completed prefixes. The zero-cost binary
    # columns certify failed comparisons in their single negative row.
    done = iter(int(r < len(cuts) and cuts[r] <= i)
                for r in range(len(case[2])) for i in range(r, H+1))
    z = list(y) + [next(done) if c else 0 for c in cost[len(y):]]
    assert next(done, None) is None
    rows = constraints.A.tocsr()
    for r, (low, high) in enumerate(zip(constraints.lb, constraints.ub)):
        start, end = rows.indptr[r:r+2]
        terms = [(int(rows.indices[p]), integer(rows.data[p])) for p in range(start, end)]
        flags = [(j, a) for j, a in terms if j >= len(y) and not cost[j] and a < 0]
        if flags:
            (j, a), = flags
            assert all(k < len(y) or k == j for k, _ in terms)
            z[j] = int(sum(b*z[k] for k, b in terms) + a >= integer(low))
    for lo, value, hi in zip(bounds.lb, z, bounds.ub, strict=True):
        assert integer(lo) <= value <= integer(hi)
    for r, (low, high) in enumerate(zip(constraints.lb, constraints.ub)):
        start, end = rows.indptr[r:r+2]
        val = sum(integer(rows.data[p])*z[rows.indices[p]] for p in range(start, end))
        assert integer(low) <= val and (high == float('inf') or val <= integer(high))
    obj = sum(integer(c)*v for c, v in zip(cost, z, strict=True))
    assert obj == sum(H+1-i for i in cuts)
    return obj, z


def direct(cost, bounds, constraints, presolve, continuous):
    lp = h.HighsLp()
    A = constraints.A
    lp.num_row_, lp.num_col_ = A.shape
    lp.col_cost_ = cost
    lp.col_lower_, lp.col_upper_ = bounds.lb, bounds.ub
    lp.row_lower_, lp.row_upper_ = constraints.lb, constraints.ub
    lp.integrality_ = ([h.HighsVarType.kContinuous]*continuous
                       + [h.HighsVarType.kInteger]*(len(cost)-continuous))
    lp.a_matrix_.num_row_, lp.a_matrix_.num_col_ = A.shape
    lp.a_matrix_.format_ = h.MatrixFormat.kColwise
    lp.a_matrix_.start_, lp.a_matrix_.index_, lp.a_matrix_.value_ = A.indptr, A.indices, A.data
    solver = h._Highs()
    for k, v in dict(output_flag=False, threads=1, mip_rel_gap=0.0, time_limit=m.CAP,
                     presolve='on' if presolve else 'off').items():
        if solver.setOptionValue(k, v) != h.HighsStatus.kOk:
            raise RuntimeError(k)
    if solver.passModel(lp) != h.HighsStatus.kOk or solver.run() == h.HighsStatus.kError:
        raise RuntimeError('HiGHS API call failed')
    info = solver.getInfo()
    return dict(presolve=presolve, continuous_temperatures=bool(continuous),
                status=solver.getModelStatus().name, objective=info.objective_function_value,
                dual=info.mip_dual_bound, gap=info.mip_gap, nodes=info.mip_node_count)


def main():
    if not __debug__:
        raise RuntimeError('Assertions required')
    panel = list(m.cases(m.ROOT))
    out = dict(scipy=m.scipy.__version__, highs=h._Highs().version(), cases={})
    for key, case in [('supplementary-six', synthetic(6, 1, 1, False)), panel[0], panel[24]]:
        data = model_data(case)
        obj, z = check_assignment(case, *data)
        entry = dict(rows=len(data[2].lb), columns=len(z), audited_feasible_cost=obj)
        if key == 'supplementary-six':
            assert z == [35, 0, -21, -15, -23, 0, 0, 0, 0, 0, 1, 1, 1, 1, 1, 0]
            entry['assignment'] = z
        entry['runs'] = [direct(*data, pre, n) for n in (0, len(case[0])) for pre in (False, True)]
        out['cases'][key] = entry
    print(json.dumps(out, indent=2, sort_keys=True))


if __name__ == '__main__':
    main()
