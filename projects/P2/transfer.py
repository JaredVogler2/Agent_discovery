"""Bound reversal lengths with dual supporting lines and primal chords."""
from functools import lru_cache
import csv
import gzip
import json
import numpy as np
from analyze import read, compare, EPS

grid = np.arange(2100,2401,5)
labels = ['Diopside','Actinolite']
library = read()
host = library['query']['Diopside'][grid-2094]


def solve(y, label):
    _, free, common, best, _ = compare(library['template'][label],y,grid)
    return common+[free]


def reverse(scores):
    return scores[1,0]-scores[0,0]>EPS and scores[0,1]-scores[1,1]>EPS


def bounds(x,y,width):
    # x,y arrays indexed by label, segment, and (upper, lower, support slope).
    lo = np.maximum(np.minimum(x[:,:,1],x[:,:,1]+width*x[:,:,2]),
                    np.minimum(y[:,:,1],y[:,:,1]-width*y[:,:,2]))-1e-8
    hi = np.maximum(x[:,:,0],y[:,:,0])+1e-8
    assert np.all(lo <= hi)
    lo = np.column_stack([lo[:,:12].min(axis=1),lo[:,12]])
    hi = np.column_stack([hi[:,:12].min(axis=1),hi[:,12]])
    # Pairwise inequalities use opposite directions for shared and free.
    if lo[1,0]-hi[0,0]>EPS and lo[0,1]-hi[1,1]>EPS:
        return 'yes'
    if hi[1,0]-lo[0,0]<=EPS or hi[0,1]-lo[1,1]<=EPS:
        return 'no'
    return 'unknown'


def path(name, difference, out, starts, proofs):
    dy = np.r_[difference,-difference,0.]
    @lru_cache(None)
    def sample(t):
        result = []
        for label in labels:
            curves = solve(host+t*difference,label)
            for j,r in enumerate(curves):
                values = list(r['coefficients'])
                proof = [name,round(25600*t),label,j,*[round(v*10**11) for v in values]]
                for row,z in r['weights'].items():
                    proof.extend([row,round(z*10**11)])
                proofs.write((' '.join(map(str,proof))+'\n').encode())
            slopes = [sum(dy[j]*v for j,v in rec['weights'].items()) for rec in curves]
            result.append([[rec['score'],rec['lower'],s] for rec,s in zip(curves,slopes)])
        return np.array(result)
    waiting = [(i/100,(i+1)/100) for i in range(40)]
    resolved = []
    for level in range(17):
        undecided = []
        for a,b in waiting:
            state = bounds(sample(a),sample(b),b-a)
            if state == 'unknown':
                undecided.append((a,b))
            else:
                resolved.append((a,b,state))
        uncertainty = sum(b-a for a,b in undecided)
        if uncertainty <= .0005:
            break
        waiting = [(u,v) for a,b in undecided for u,v in [(a,(a+b)/2),((a+b)/2,b)]]
    assert uncertainty <= .0005
    spans = sorted(resolved+[(a,b,'unknown') for a,b in undecided])
    for (a,b,_),(c,d,_) in zip(spans,spans[1:]):
        assert a<b==c<d
    assert spans[0][0]==0 and spans[-1][1]==.4
    for i in range(41):
        t = i/100
        x = sample(t)[:,:,0]
        scores = np.column_stack([x[:,:12].min(axis=1),x[:,12]])
        hit = reverse(scores)
        starts.writerow([name,t,*scores.ravel(),int(hit)])
        for a,b,state in spans:
            if a<=t<=b and state!='unknown':
                assert (state=='yes') == hit
    lower = 0.
    widest = None
    for a,b,state in spans:
        out.writerow([name,a,b,state])
        if state == 'yes':
            lower += b-a
            if widest is None or b-a>widest[0]:
                widest = (b-a,(a+b)/2)
    print(name,lower,lower+uncertainty,len(spans),sample.cache_info().currsize,flush=True)
    return widest


def ranking(rank,name,t,difference,save=None):
    y = host+t*difference
    curves = {k:solve(y,k) for k in library['template']}
    for k,r in curves.items():
        rank.writerow([name,t,k,min(p['score'] for p in r[:-1]),r[-1]['score']])
    if save:
        record = {'query':labels[0],'alternative':labels[1],'contaminant':name,'alpha':t}
        for k in labels:
            record[k] = dict(independent=curves[k][-1],shared=curves[k][:-1])
        with open(save+'.json','w') as f:
            json.dump(record,f,indent=2)
            f.write('\n')


def main():
    with open('transfer-reflectance.csv') as f:
        rows=csv.reader(f)
        next(rows)
        salts = {r[1]:np.array(r[3:],dtype=float) for r in rows}
    salts.update(library['mix'])
    salts['Neutral']=np.full(313,.5)
    with gzip.GzipFile('supports.gz','wb',mtime=0) as proofs, open('spans.csv','w') as f, open('grid.csv','w') as g, open('ranks.csv','w') as h:
        out, starts, rank = map(csv.writer,[f,g,h])
        out.writerow(['contaminant','left','right','reversing'])
        starts.writerow('contaminant alpha shared_D independent_D shared_A independent_A reversal'.split())
        rank.writerow('contaminant alpha label shared independent'.split())
        selected = False
        for name,x in salts.items():
            difference = x[grid-2094]-host
            widest = path(name,difference,out,starts,proofs)
            ranking(rank,name,.15,difference,'gypsum' if name=='Gypsum' else None)
            if widest and not selected and name not in ['Gypsum','Neutral']:
                ranking(rank,name,widest[1],difference,'reversal')
                selected = True


if __name__ == '__main__':
    main()
