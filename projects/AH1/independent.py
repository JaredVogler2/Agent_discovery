"""Independent primary classification by Boolean encoding and CP-SAT."""
import csv
from ortools.sat.python import cp_model as cp

def classify(center):
    assert len(center)==65
    m=cp.CpModel()
    # One centikelvin is 100 subunits. At most 66 arcs in a simple cycle.
    S=100
    x=[]
    for i,t in enumerate(center):
        bound=10+(i%2)*350
        base=center[i-i%2]
        x.append(m.new_int_var((base-bound)*S,(base+bound)*S,''))
        if i:
            m.add_linear_constraint(x[i]-x[i-1],-350*S,350*S)
    def all_levels(i,restart):
        flags=[]
        for d in range(1,5 if restart else 9):
            z=m.new_bool_var('')
            difference=x[i]-x[i+d]
            cut=(75 if restart else 50)*d*S
            m.add(difference<=cut).only_enforce_if(z)
            m.add(difference>=cut+1).only_enforce_if(~z)
            flags.append(~z if restart else z)
        v=m.new_bool_var('')
        m.add_bool_and(flags).only_enforce_if(v)
        m.add_bool_or([~z for z in flags]).only_enforce_if(~v)
        return v
    p=[all_levels(i,False) for i in range(57)]
    # An R with P on either side exists iff the greedy earliest scan succeeds.
    hits=[]
    for j in range(1,56):
        r=all_levels(j,True)
        left,right,hit=[m.new_bool_var('') for i in range(3)]
        m.add_max_equality(left,p[:j])
        m.add_max_equality(right,p[j+1:])
        m.add_min_equality(hit,[left,r,right])
        hits.append(hit)
    event=m.new_bool_var('')
    m.add_max_equality(event,hits)
    solver=cp.CpSolver()
    solver.parameters.num_search_workers=1
    def possible(label):
        m.clear_assumptions()
        m.add_assumption(label)
        state=solver.solve(m)
        if state==cp.INFEASIBLE:return False
        assert state in (cp.OPTIMAL,cp.FEASIBLE)
        values=[solver.value(v) for v in x]
        P=[i for i in range(57) if all(values[i]-values[i+d]<=50*S*d for d in range(1,9))]
        R=[i for i in range(57) if all(values[i]-values[i+d]>75*S*d for d in range(1,5))]
        assert bool(P and any(P[0]<r<P[-1] for r in R))==bool(solver.value(event))
        return True
    return int(possible(event)),int(possible(~event))

if __name__=='__main__':
    with open('independent.csv','w') as f:
        out=csv.writer(f,lineterminator='\n')
        out.writerow(['station','date','possible_double','possible_no_double'])
        for row in csv.DictReader(open('profiles.csv')):
            if row['status']!='eligible':continue
            result=classify(list(map(int,row['grid_centi_C'].split())))
            out.writerow([row['station'],row['date'],*result])
            f.flush()
