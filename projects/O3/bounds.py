"""Exact piecewise-affine deletion bounds and independent branch verification."""
import csv,itertools
from statistics import fmean
from historical import delta,phi

CORNERS=[(10,0),(0,10),(-10,10),(-10,0),(0,-10),(10,-10)]


def extend(b,a,sign,v):
    # Follow the branch at b + sign/3 to limiting argument b+v.
    active=3*a<3*b+sign<=6*a
    return b+v-a if active else 0


def hexagon(g,h,a):
    out=[delta(g,h,a,'nominal')]
    for p,q in zip(CORNERS,CORNERS[1:]+CORNERS[:1]):
        for pts in [[(0,0),p],[(0,0),p,q]]:
            i,j=map(sum,zip(*pts))
            for x,y in pts:
                out.append(extend(g+h,a,i+j,x+y)-extend(g,a,i,x)-extend(h,a,j,y))
    return min(out),max(out)


def naive(g,h,a):
    def extremes(b):
        vals=[phi(b,a,'nominal')]
        for side in [-1,1]:
            vals.extend(extend(b,a,side,v) for v in [0,side*10])
        return min(vals),max(vals)
    l,r,z=map(extremes,(g,h,g+h))
    return z[0]-l[1]-r[1],z[1]-l[0]-r[0]


def branches(b,a):
    # Actual gaps within (b-10,b+10) share integer boundaries.
    # Keep lower, upper, strict flags, and the slope of the branch.
    for lo,hi,on in [(0,a,0),(a,2*a,1),(2*a,180,0)]:
        x,y=max(lo,b-10),min(hi,b+10)
        if x<y:
            yield x,y,True,y==b+10,on


def alternate(g,h,a):
    results=[]
    for p,q,w in itertools.product(branches(g,a),branches(h,a),branches(g+h,a)):
        # Relative interiors after intersecting z=x+y must be nonempty.
        lo=max(p[0]+q[0],w[0])
        hi=min(p[1]+q[1],w[1])
        if lo>=hi:  # all lower endpoints are strict
            continue
        candidates=[*itertools.product(p[:2],q[:2]),
                    *((x,z-x) for x,z in itertools.product(p[:2],w[:2])),
                    *((z-y,y) for y,z in itertools.product(q[:2],w[:2]))]
        for x,y in candidates:
            if p[0]<=x<=p[1] and q[0]<=y<=q[1] and w[0]<=x+y<=w[1]:
                results.append(w[4]*(x+y-a)-p[4]*(x-a)-q[4]*(y-a))
    return min(results),max(results)


def main():
    lookup={}
    with open('extrema.csv','w',newline='') as f:
        wr=csv.writer(f)
        wr.writerow('a g h low high independent_low independent_high'.split())
        for a in [20,30,40]:
            for g in range(10,170,10):
                for h in range(10,180-g,10):
                    l,r=hexagon(g,h,a)
                    assert (l,r)==alternate(g,h,a)
                    x,y=naive(g,h,a)
                    assert x<=l<=r<=y
                    lookup[a,g,h]=l,r,x,y
                    wr.writerow([a,g,h,l,r,x,y])
    print('grid verified',len(lookup))
    with open('deletions.csv') as f:
        rows=list(csv.DictReader(f))
    grouped={}
    for row in rows:
        a,g,h=(int(row[k]) for k in ['a','g','h'])
        l,r,x,y=lookup[a,g,h]
        z=float(row['fine'])
        assert l<=z<=r
        nominal,uniform=float(row['nominal']),float(row['uniform'])
        mid=(l+r)/2
        def worst(s):
            return max(r-s,s-l)
        vals=(int(x<l or y>r),int(l<0<r),int(abs(uniform-mid)>1e-9),r-l,y-x,
              worst(nominal),worst(uniform),worst(mid),(mid-z)**2,(uniform-z)**2,(nominal-z)**2)
        tag='shift' if int(row['origin']) else 'a'+str(a)
        if tag=='a30':
            grouped.setdefault('all',[]).append(vals)
        if int(row['tied']):
            grouped.setdefault(tag,[]).append(vals)
            if tag=='a30' and not int(row['fine_contact']):
                grouped.setdefault('no_contact',[]).append(vals)
    print('rows verified',len(rows))
    with open('bounds.csv','w',newline='') as f:
        wr=csv.writer(f)
        wr.writerow('subset n tighter ambiguous improved width naive_width worst_nominal worst_uniform worst_mid mse_mid mse_uniform mse_nominal'.split())
        for k,v in grouped.items():
            vals=[sum(x) if j<3 else fmean(x) for j,x in enumerate(zip(*v))]
            print(k,len(v),*[round(z,5) for z in vals])
            wr.writerow([k,len(v),*vals])


if __name__=='__main__':
    main()
