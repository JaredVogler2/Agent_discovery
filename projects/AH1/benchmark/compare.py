"""Matched AH1 runs. Python 3.12, NumPy and SciPy. Run in this directory."""
import csv
import json
import os
import platform
import sys
import time
import warnings
from collections import deque
from heapq import heapify, heappush, heappop
from pathlib import Path

import numpy as np
import scipy
from scipy.optimize import Bounds, LinearConstraint, milp
from scipy.sparse import csc_matrix
from scipy.optimize._highspy import _core
from smt_bench import cases, load_verifier

ROOT = Path(__file__).resolve().parents[1]
V = load_verifier(ROOT)
CAP = 5.0


def highest(low, high, a, w):
    """Minimax paths from all ceiling seeds on the w-th power of the suffix."""
    h = high.copy()
    queue = [(h[i], i) for i in range(a, len(h))]
    heapify(queue)
    while queue:
        height, i = heappop(queue)
        if height != h[i]:
            continue
        for j in range(max(a, i-w), min(i+w+1, len(h))):
            candidate = max(height, low[j])
            if candidate < h[j]:
                h[j] = candidate
                heappush(queue, (candidate, j))
    return h


def first_window_min(low, a, H, w):
    """Yield F_i in order. Process only the windows consumed by the caller."""
    q = deque()
    nxt = a+1
    for i in range(a, H+1):
        while q and q[0] <= i:
            q.popleft()
        while nxt <= i+w:
            while q and low[nxt] <= low[q[-1]]:
                q.pop()
            q.append(nxt)
            nxt += 1
        yield i, low[q[0]]


def graph(case, path=False, reset=True):
    """Use either the generic highest flood or the boundary escape flood.
    Neither calls the AH1 reference deadline or witness routine.
    """
    boxes, edges, stages, H = case
    bounds = V.tight(boxes, edges)
    if bounds is None:
        return None
    n = len(boxes)
    D = n+1
    y, cuts = [], []
    for stage in stages:
        a = len(y)
        if a > H:
            break
        s, c, w, strict = stage
        L, U = V.oriented(bounds, stage)
        tilt = int(not strict)
        low = [x*D + tilt*i for i,x in enumerate(L)]
        high = [x*D + tilt*i for i,x in enumerate(U)]
        b = None
        if path:
            # Escape flood for the longest avoidable prefix. In the tilted
            # coordinates all hits are strict. The floor is the exit marker.
            f = []
            m = high[a]
            for i, barrier in first_window_min(low, a, H, w):
                m = min(m, high[i])
                if m < barrier:
                    b = i
                    break
                f.append(barrier)
            h = low.copy()
            if f:
                level = f[-1]
                for i in range(a+len(f)-1, a-1, -1):
                    level = max(level, f[i-a])
                    h[i] = max(level, low[i])
        else:
            h = highest(low, high, a, w)
            # The first strict hit of this flooding equals the deadline.
            for i, next_min in first_window_min(h, a, H, w):
                if h[i] < next_min:
                    b = i
                    break
        # Anchor the new stage in the untilted coordinates. The decreasing
        # cone preserves all earlier failures. No hypothesis about h[a].
        cone = U[a]*D
        for i in range(a, n if b is None else b+1):
            x = h[i] - tilt*i
            if reset:
                x = max(x, cone)
            y.append(s*(x-D*c[i]))
            if i < n-1:
                p, q = edges[i]
                cone += D*(min(s*p,s*q) + c[i+1]-c[i])
        if b is None:
            break
        cuts.append(b)
    y.extend(s*(L[i]-c[i])*D for i in range(len(y), n))
    return cuts, y, D


def highs(case, presolve=False, continuous=False):
    """One aggregate optimization. No candidate deadline, greedy or flood.
    One-way witness implications suffice since all completion bits cost 1.
    """
    boxes, edges, stages, H = case
    n = len(boxes)
    D = n+1
    lo, hi = V.tight(boxes, edges)
    lower = [v*D for v in lo]
    upper = [v*D for v in hi]
    cost = [0.0]*n
    rows, cols, data, lb, ub = [], [], [], [], []
    def bit(weight):
        lower.append(0)
        upper.append(1)
        cost.append(weight)
        return len(lower)-1
    def row(terms, low=0, high=np.inf):
        for k, value in terms:
            rows.append(len(lb))
            cols.append(k)
            data.append(value)
        lb.append(low)
        ub.append(high)
    for i,(p,q) in enumerate(edges):
        row([(i+1,1),(i,-1)], D*p, D*q)
    prev = None
    for r, (s,c,w,strict) in enumerate(stages):
        # B[r,i] = 1 if stage r has occurred by i. Starts are strictly ordered.
        done = {i:bit(1) for i in range(r,H+1)}
        for i, hit in done.items():
            if i>r:
                row([(hit,1),(done[i-1],-1)])
            parent = prev[i-1] if r else None
            if r:
                row([(parent,1),(hit,-1)])
            terms = [(hit,1)]
            if r:
                terms.append((parent,-1))
            p = q = 0
            for j in range(i+1,i+w+1):
                p += edges[j-1][0]
                q += edges[j-1][1]
                # X_i-X_j >= 1 (weak) or >= 0 (strict) in scaled units.
                low_delta = max(lo[j]-hi[i],p)
                high_delta = min(hi[j]-lo[i],q)
                minimum, maximum = sorted((-s*low_delta*D,-s*high_delta*D))
                threshold = int(not strict) - D*(c[i]-c[j])
                if minimum >= threshold:   # guaranteed non-hit
                    break
                if maximum < threshold:    # cannot certify a miss
                    continue
                fail = bit(0)
                row([(i,s),(j,-s),(fail,minimum-threshold)],minimum)
                terms.append((fail,1))
            else:
                # Prior prefix complete implies a hit or a failing comparison.
                row(terms,0 if r else 1)
        prev = done
    mat = csc_matrix((data,(rows,cols)),shape=(len(lb),len(cost)),dtype=float)
    with warnings.catch_warnings():
        warnings.filterwarnings('ignore',message='Unrecognized options detected.*threads.*')
        itype = [0]*n + [1]*(len(cost)-n) if continuous else 1
        sol = milp(np.array(cost), integrality=itype, bounds=Bounds(lower,upper),
                   constraints=LinearConstraint(mat,lb,ub),
                   options={'time_limit':CAP,'mip_rel_gap':0.0,'threads':1,'presolve':presolve})
    meta = dict(variables=len(cost),constraints=len(lb),status=sol.status,
                message=sol.message,nodes=sol.mip_node_count,gap=sol.mip_gap)
    if sol.status!=0:
        return None, meta
    rounded = np.rint(sol.x)
    if continuous:
        # Every active row on temperature variables is an integer difference
        # bound after fixing the binary decisions. A common floor preserves
        # those bounds. A tiny common translation helps with roundoff.
        rounded[:n] = np.floor(sol.x[:n]+1e-6)
    first = n if continuous else 0
    if np.max(np.abs(rounded[first:]-sol.x[first:]))>1e-4 or abs(sol.fun-round(sol.fun))>1e-4:
        raise ValueError('nonintegral incumbent')
    y = [int(t) for t in rounded[:n]]
    cuts = []
    for i in range(H+1):
        if len(cuts)==len(stages):
            break
        s,c,w,strict=stages[len(cuts)]
        v=s*y[i]+c[i]*D
        f=min(s*y[j]+c[j]*D for j in range(i+1,i+1+w))
        if (v<f if strict else v<=f):
            cuts.append(i)
    if sum(H+1-b for b in cuts)!=round(sol.fun):
        raise ValueError('integral objective differs from exact ordered scan')
    return (cuts,y,D), meta


def run(directory, original=False):
    if not __debug__:
        raise RuntimeError('Run without -O')
    if (directory/'compare_runs.csv').exists():
        raise FileExistsError('Choose a fresh output directory')
    directory.mkdir(exist_ok=True,parents=True)
    def mixed(case):
        return highs(case,presolve=True,continuous=True)
    methods = {'greedy':V.construct, 'heap':graph,
               'marker':lambda case:graph(case,path=True), 'highs':highs if original else mixed}
    # One untimed, disjoint smoke case to initialize dynamic libraries.
    from smt_bench import synthetic
    warm = synthetic(24,2,2,False)
    for fn in methods.values():
        fn(warm)
    meta = {'python': sys.version, 'platform':platform.platform(),
            'numpy':np.__version__, 'scipy':scipy.__version__,
            'highs':'.'.join(str(getattr(_core,'HIGHS_VERSION_'+k))
                              for k in ('MAJOR','MINOR','PATCH')),
            'highs_threads':1,'presolve':not original, 'continuous_temperatures':not original,'solver_limit_s':CAP,
            'timer':'perf_counter_ns','rounds':3, 'micro_batch':11,
            'cpu':next((x.strip() for x in Path('/proc/cpuinfo').read_text().splitlines()
                        if x.startswith('model name')), 'unknown') if Path('/proc/cpuinfo').exists() else platform.processor()}
    (directory/'compare_meta.json').write_text(json.dumps(meta,indent=2)+'\n')
    panel = list(cases(ROOT))
    with (directory/'compare_runs.csv').open('x',newline='') as f:
        out=csv.writer(f,lineterminator='\n')
        out.writerow('case round position method status batch total_ns cuts denominator numerators diagnostic'.split())
        for rnd in range(3):
            for j,(key,case) in enumerate(panel):
                order = list(methods)
                i = (rnd+j)%len(order)
                order = order[i:]+order[:i]
                vectors = {}
                for pos,name in enumerate(order):
                    fn = methods[name]
                    reps = 1 if name=='highs' else 11
                    start = time.perf_counter_ns()
                    results = [fn(case) for _ in range(reps)]
                    elapsed = time.perf_counter_ns()-start
                    info = {}
                    if name=='highs':
                        answer, info = results[0]
                    else:
                        answer = results[0]
                        assert all(x==answer for x in results)
                    state = 'ok'
                    if answer is None:
                        state = 'limit' if info.get('status')==1 else 'error'
                        cuts, y, D = [], [], ''
                    else:
                        cuts,y,D = answer
                        V.replay(case,answer)
                        vectors[name] = cuts
                    out.writerow([key,rnd+1,pos+1,name,state,reps,elapsed,
                                  ' '.join(map(str,cuts)), D, ' '.join(map(str,y)),
                                  json.dumps(info,sort_keys=True)])
                    f.flush()
                    if state!='ok':
                        print(rnd+1,key,name,state,info,flush=True)
                if any(x!=vectors['greedy'] for x in vectors.values()):
                    print('DISCREPANCY',key,vectors,flush=True)
            print('round',rnd+1,'done',flush=True)


if __name__=='__main__':
    run(Path(sys.argv[1]) if len(sys.argv)>1 else Path('rerun'), '--original' in sys.argv[2:])
