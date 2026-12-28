"""Global continuous shift minimax matching via small linear programs."""
import csv
import json
import numpy as np
from scipy.optimize import linprog

EPS = 1e-6
SCENARIOS = [('primary',6,5), ('two',2,5), ('coarse',6,20),
             ('raw',6,5), ('mix',6,5)]
BOX = [(0.5,1.5),(-.30,.30),(-.10,.10),(0.,1.5),(0.,4.)]


def read():
    groups = {k:{} for k in ('template','query','mix')}
    with open('reflectance.csv') as f:
        rows = csv.reader(f)
        assert next(rows)[3:] == list(map(str, range(2094,2407)))
        for role, label, _, *values in rows:
            groups[role][label] = np.array(values, dtype=float)
    return groups


def segment(y, t, lo, hi, dx, raw):
    # x = (gain, offset, slope, gain*fraction, maximum error).
    one = np.ones(len(y))
    A = np.vstack([np.column_stack([lo, one, t, dx, -one]),
                   np.column_stack([-hi, -one, -t, -dx, -one]),
                   [-1.,0.,0.,1.,0.]])
    rhs = np.r_[y, -y, 0.]
    box = BOX.copy()
    if raw:
        box[:3] = [(1.,1.), (0.,0.), (0.,0.)]
    if not np.any(dx):
        box[3] = (0.,0.)
    obj = np.array([0.,0.,0.,0.,1.])
    result = linprog(obj, A_ub=A, b_ub=rhs, bounds=box, method='highs',
                     options={'primal_feasibility_tolerance':1e-9,
                              'dual_feasibility_tolerance':1e-9})
    assert result.success, result.message
    z = np.minimum(0., result.ineqlin.marginals)
    coeff = obj - A.T@z
    lower = rhs@z + np.min(np.array(box)*coeff[:,None], axis=1).sum()
    a,b,c,h,e = result.x
    offset = b+c*t+h*dx
    rec = max(np.max(a*lo+offset-y), np.max(y-a*hi-offset), 0.)
    assert abs(rec-e) < EPS and abs(e-lower) < EPS
    assert max(A@result.x-rhs) < EPS and all(l-EPS<=v<=u+EPS for (l,u),v in zip(box,result.x))
    return dict(score=e, lower=lower, coefficients=[a,b,c,h],
                weights={int(i):float(z[i]) for i in np.flatnonzero(z)})


def compare(x, y, centers, radius=6, raw=False):
    t = (centers-2250)/150
    shifts = np.arange(-radius,radius+1)
    grid = x[centers[:,None]-2094+shifts]
    zero = np.zeros(len(y))
    fixed = segment(y,t,grid[:,radius],grid[:,radius],zero,raw)
    free = segment(y,t,grid.min(axis=1),grid.max(axis=1),zero,raw)
    common = []
    for j, k in enumerate(shifts[:-1]):
        step = segment(y,t,grid[:,j],grid[:,j],grid[:,j+1]-grid[:,j],raw)
        step['start'] = int(k)
        common.append(step)
    best = min(common, key=lambda row:row['score'])
    a,b,c,h = best['coefficients']
    delta = best['start']+h/a
    fit = a*np.interp(centers+delta,np.arange(2094,2407),x)+b+c*t
    assert abs(max(abs(fit-y))-best['score']) <= EPS
    assert free['score'] <= best['score']+EPS and best['score'] <= fixed['score']+EPS
    return fixed, free, common, best, delta


def summarize(out, name, results, omit=None):
    labels = [q for q in results if q != omit]
    any_added = isolated = 0
    for q in labels:
        d = results[q]
        tol = d[q][1]
        rivals = [i for i in labels if i!=q]
        added = [i for i in rivals if d[i][2] <= tol-EPS and d[i][1] >= tol+EPS]
        unique = min(d[i][1] for i in rivals) > tol+EPS
        any_added += bool(added)
        isolated += bool(added and unique)
        stats = []
        for k in range(3):
            gap = min(d[i][k] for i in rivals)-d[q][k]
            stats.extend([d[q][k],gap,int(gap>EPS),int(d[q][k]<=.02),
                          sum(d[i][k]<=.02 for i in rivals)])
        if omit is None:
            out.writerow([name,q,' '.join(added),int(unique),*stats])
    return any_added, isolated


def main():
    data = read()
    centers = np.arange(2100,2401,5)
    for x in data['template'].values():
        for d in (-2.5, 2.5):
            y = .9*np.interp(centers+d,np.arange(2094,2407),x)+.04+.02*(centers-2250)/150
            assert compare(x,y,centers)[3]['score'] <= EPS
    options = []
    with open('pairs.csv','w') as p, open('queries.csv','w') as qf:
        pairs, queries = csv.writer(p), csv.writer(qf)
        pairs.writerow('scenario query template fixed shared independent delta gain offset slope lower'.split())
        queries.writerow(['scenario','query','added','unique']+[f'{m}_{k}' for m in
                          ['fixed','shared','independent'] for k in ['correct','gap','hit','true02','wrong02']])
        for name,radius,step in SCENARIOS:
            centers = np.arange(2100,2401,step)
            results = {}
            for q,y in data['query'].items():
                if name == 'mix':
                    y = .85*y+.15*data['mix']['Gypsum']
                d = {}
                for i,x in data['template'].items():
                    fixed, free, common, best, delta = compare(x,y[centers-2094],centers,radius,name=='raw')
                    d[i] = [r['score'] for r in [fixed,best,free]]
                    pairs.writerow([name,q,i,*d[i],delta,*best['coefficients'][:3],
                                    min(r['lower'] for r in common)])
                results[q] = d
                if name == 'primary':
                    tol = d[q][1]
                    for i, (_,s,ind) in d.items():
                        if i != q:
                            options.append((ind<=tol-EPS and s>=tol+EPS,s-ind,q,i))
            print(name, *summarize(queries,name,results))
            if name == 'primary':
                for label in results:
                    print('omit',label,*summarize(None,name,results,label))
    added,gap,q,i = max(options)
    centers = np.arange(2100,2401,5)
    y = data['query'][q][centers-2094]
    witness = {'query':q,'alternative':i,'added':bool(added)}
    for label in [q,i]:
        _,free,common,_,_ = compare(data['template'][label],y,centers)
        witness[label] = dict(independent=free,shared=common)
    with open('witness.json','w') as f:
        json.dump(witness,f,indent=2)
        f.write('\n')


if __name__ == '__main__':
    main()
