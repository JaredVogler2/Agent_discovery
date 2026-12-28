"""Two reciprocal contrasts and a matching equioscillating approximation."""
import csv
import mpmath as m
m.mp.dps=55
for name in ('fixed','even'):
    x=[m.mpf(r['x']) for r in csv.DictReader(open('targets.csv')) if r['design']==name]
    for sign in (-1,1):
        for k in range(1,51):
            n=1+sign*m.mpf(k)/1000
            bounds=[]
            for a,b in [(1,n),(n,1)]:
                # Project x^b onto span(1,x^a,x^2). Cofactors cancel that span.
                base=[[1,t**a,t*t] for t in x]
                w=[(-1)**i*m.det(m.matrix(base[:i]+base[i+1:])) for i in range(4)]
                z=m.matrix([t**b for t in x])
                bounds.append(80*abs(m.fdot(w,z))/sum(map(abs,w)))
                if a==1:
                    c,d,e,f=m.lu_solve(m.matrix([row+[m.sign(u)] for row,u in zip(base,w)]),z)
            A=max(80,80/d)
            assert abs(abs(A*f)-max(bounds))<1e-44
            if max(bounds)>m.mpf('.006'):
                print(name,sign,k,m.nstr(max(bounds),13))
                break
            assert abs(A*c)<=20 and abs(A*e)<=5 and A<=120 and A*d<=120
        else: raise AssertionError
