"""Reified valley indicators exactly encode feasibility of all anchored orders."""
from ortools.sat.python import cp_model
from orders import anchored,triples,direction,cost,valid
from itertools import combinations


def solve(X,original,forced=False,fixed=()):
    model=cp_model.CpModel()
    rows=range(4)
    cols=range(len(X[0]))
    N=list(map(sum,X))
    Y=[[model.new_int_var(0,N[i],f'y{i}_{t}') for t in cols] for i in rows]
    decreases=[]
    for i in rows:
        for j in fixed:
            model.add(Y[i][j]==X[i][j])
    for i in rows:
        model.add(sum(Y[i])==N[i])
        for t in cols:
            dec=model.new_int_var(0,X[i][t],'')
            model.add(dec>=X[i][t]-Y[i][t])
            decreases.append(dec)
    greater={}
    for j in rows:
        for i in rows:
            if i==j: continue
            for t in cols:
                b=greater[i,j,t]=model.new_bool_var('')
                delta=N[j]*Y[i][t]-N[i]*Y[j][t]
                model.add(delta>=1).only_enforce_if(b)
                model.add(delta<=0).only_enforce_if(~b)
    flags={}
    for j in rows:
        for i,k in combinations([r for r in rows if r!=j],2):
            for t in cols:
                valley=flags[i,j,k,t]=model.new_bool_var('')
                a,b=greater[i,j,t],greater[k,j,t]
                model.add_bool_and([a,b]).only_enforce_if(valley)
                model.add_bool_or([~a,~b]).only_enforce_if(~valley)
    targets=[]
    for o in anchored:
        banned=[flags[min(i,k),j,max(i,k),t] for i,j,k in triples[o] for t in cols]
        if direction(o)==original:
            if forced:
                model.add_bool_or(banned)
        else:
            ok=model.new_bool_var('')
            model.add_bool_and([~v for v in banned]).only_enforce_if(ok)
            targets.append(ok)
    model.add_bool_or(targets)
    model.minimize(sum(decreases))
    solver=cp_model.CpSolver()
    solver.parameters.num_search_workers=1
    solver.parameters.random_seed=20261228
    solver.parameters.max_time_in_seconds=30
    outcome=solver.solve(model)
    if fixed and outcome==cp_model.INFEASIBLE:
        return None
    if outcome not in (cp_model.OPTIMAL,cp_model.FEASIBLE):
        raise RuntimeError((solver.status_name(outcome),X,original,forced))
    W=tuple(tuple(solver.value(x) for x in row) for row in Y)
    orders=valid(W)
    assert any(direction(o)!=original for o in orders)
    if forced:
        assert all(direction(o)!=original for o in orders)
    k=cost(X,W)
    assert k==solver.objective_value
    return int(round(solver.best_objective_bound)),k,W,orders
