"""Untimed diagnostic. Check the solver's claim by fixing a known feasible
profile and verifying every integer row, bound and objective explicitly."""
import json
import numpy as np
import compare as m


def run():
    key,case = list(m.cases(m.ROOT))[24]
    assert key == 'field-USM00072357-2026-01-01'
    greedy = m.V.construct(case)
    m.V.replay(case,greedy)
    out = {'case':key, 'greedy':greedy[0]}
    for enabled in (True,False):
        result, meta = m.highs(case,presolve=enabled)
        if result:
            m.V.replay(case,result)
        out[str(enabled)] = dict(cuts=result[0] if result else None, meta=meta)
    original = m.milp
    def fixed(cost, **opts):
        bounds = opts['bounds']
        y = greedy[1]
        bounds.lb = bounds.lb.copy()
        bounds.ub = bounds.ub.copy()
        assert all(l<=t<=u for l,t,u in zip(bounds.lb,y,bounds.ub))
        bounds.lb[:len(y)] = bounds.ub[:len(y)] = y
        sol = original(cost,**opts)
        assert sol.status == 0
        ints = [int(round(x)) for x in sol.x]
        assert all(l<=t<=u for l,t,u in zip(bounds.lb,ints,bounds.ub))
        constraints = opts['constraints']
        rows = constraints.A.tocsr()
        for i,(l,u) in enumerate(zip(constraints.lb,constraints.ub)):
            start,stop = rows.indptr[i:i+2]
            val = sum(int(rows.data[j])*ints[rows.indices[j]] for j in range(start,stop))
            assert l<=val<=u
        obj = sum(int(c)*t for c,t in zip(cost,ints))
        assert obj == sum(case[-1]+1-i for i in greedy[0])
        out['audited_feasible_cost'] = obj
        return sol
    m.milp=fixed
    try:
        m.highs(case)
    finally:
        m.milp=original
    print(json.dumps(out,indent=2,sort_keys=True))

if __name__=='__main__':
    if not __debug__:
        raise SystemExit('Run without -O')
    run()
