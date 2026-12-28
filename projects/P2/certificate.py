"""Verify selected P2 witnesses with rational arithmetic only."""
import csv
from fractions import Fraction as F
import json
import sys

wave = list(range(2100,2401,5))
one = F(1)
half = F(1,2)
box = [(half, 3*half), (F(-3,10),F(3,10)), (F(-1,10),F(1,10)), (0,3*half), (0,4)]


def lower(record,x,y):
    coeff = [F(0)]*4+[F(1)]
    val = F(0)
    for row,z in record['weights'].items():
        assert z <= 0
        i = int(row)
        if i == 122:
            a = [-1,0,0,1,0]
            rhs = 0
        else:
            assert 0 <= i < 122
            sign = 1 if i<61 else -1
            u = wave[i%61]
            if 'start' in record:
                p = x[u+record['start']]
                slope = x[u+record['start']+1]-p
            else:
                p = (min if sign==1 else max)(x[u+k] for k in range(-6,7))
                slope = 0
            a = [sign*p,sign,sign*F(u-2250,150),sign*slope,-1]
            rhs = sign*y[u]
        val += z*rhs
        coeff = [c-z*v for c,v in zip(coeff,a)]
    return val+sum(min(c*l,c*h) for c,(l,h) in zip(coeff,box))


def fit(record,x,y):
    a,b,c,h = [min(u,max(l,s)) for s,(l,u) in zip(record['coefficients'],box)]
    h = min(h,a)
    errors = []
    shifts = []
    for u in wave:
        base = b+c*F(u-2250,150)
        if 'start' not in record:
            target = (y[u]-base)/a
            candidates = []
            for k in range(-6,6):
                p,q = x[u+k], x[u+k+1]
                f = min(one,max(F(0),(target-p)/(q-p))) if q!=p else F(0)
                candidates.append((abs(base+a*(p+f*(q-p))-y[u]),k+f))
            err, shift = min(candidates)
            shifts.append((u,shift))
            errors.append(err)
        else:
            p = x[u+record['start']]
            errors.append(abs(base+a*p+h*(x[u+record['start']+1]-p)-y[u]))
    return max(errors), shifts


def main(stem):
    with open(stem+'.json') as f:
        data = json.load(f,parse_float=F)
    files = ['reflectance.csv']
    if stem=='reversal':
        files.append('transfer-reflectance.csv')
    values = {}
    for file in files:
        with open(file) as f:
            for r in csv.DictReader(f):
                values[r['role'],r['class']] = {i:F(r[str(i)]) for i in range(2094,2407)}
    q,alt = data['query'],data['alternative']
    y = values['query',q]
    if 'alpha' in data:
        t = data['alpha']
        z = values['mix',data['contaminant']]
        y = {i:(1-t)*y[i]+t*z[i] for i in y}
        print('mixture', data['contaminant'], t)
    scores = {}
    for label in [q,alt]:
        x = values['template',label]
        assert all(0<=s<=2 for s in x.values()) and all(0<=s<=2 for s in y.values())
        parts = data[label]['shared']
        assert [r['start'] for r in parts] == list(range(-6,6))
        bounds = [lower(r,x,y) for r in parts]
        upper = [fit(r,x,y)[0] for r in parts]
        assert all(0<=u-l<F(1,10**6) for l,u in zip(bounds,upper))
        rec = data[label]['independent']
        low = lower(rec,x,y)
        high, shifts = fit(rec,x,y)
        assert 0<=high-low<F(1,10**6)
        scores[label] = min(bounds), min(upper), low, high
        print(label,'shared then independent bounds',*(float(v) for v in scores[label]))
        print('segment lower bounds',*[round(float(v),10) for v in bounds])
        if label == alt:
            with open(stem+'-shifts.csv','w') as f:
                out = csv.writer(f)
                out.writerow(['nm','shift_exact_nm','shift_nm'])
                out.writerows((u,str(s),float(s)) for u,s in shifts)
    if 'alpha' in data:
        assert scores[q][1]+F(1,10**6) < scores[alt][0]
        assert scores[alt][3]+F(1,10**6) < scores[q][2]
        print('certified ranking reversal')
    else:
        assert scores[alt][3] < scores[alt][0]
        print('certified gap', float(scores[alt][0]-scores[alt][3]))


if __name__ == '__main__':
    main(sys.argv[1])
