"""Exact interval projection and independent arrangement audit."""
from fractions import Fraction as F
from itertools import product
from collections import Counter
import csv
from analyze import pattern


def intersect(groups):
    # Each entry is (strict lower lines, weak upper lines, lower shift).
    l,u=F(-8),F(8)
    incl_l=incl_u=True
    for lower,upper,shift in groups:
        for (x,i),(y,j) in product(lower,upper):
            # x-i*h+shift < y-j*h
            a,b=j-i,y-x-shift
            if a==0:
                if b<=0:return
            elif a>0 and b<=a*u:
                u=F(b,a)
                incl_u=False
            elif a<0 and b<=a*l:
                l=F(b,a)
                incl_l=False
            if l>=u:return
    return l,u,incl_l,incl_u


def branches(mask,n):
    L,U,M,V,absent=[],[],[],[],[]
    D=len(mask)
    for i in range(n):
        z=[t for t,v in enumerate(mask) if v & (1<<i)]
        if not z:
            absent.append(i)
            continue
        first,last=z[0],z[-1]
        if last-first+1!=len(z):return
        U.append((first,i))
        M.append((last,i))
        if first>0:L.append((first-1,i))
        if last<D-1:V.append((last+1,i))
    for ends in product([False,True],repeat=len(absent)):
        l=L+[(D-1,i) for i,e in zip(absent,ends) if not e]
        v=V+[(0,i) for i,e in zip(absent,ends) if e]
        result=intersect([(l,U,0),(M,v,0),(l,v,1),(M,U,-4)])
        if result:
            yield result,U,v


def union(intervals):
    out=[]
    for a,b,i,j in sorted(intervals):
        if not out or a>out[-1][1] or (a==out[-1][1] and not (i or out[-1][3])):
            out.append((a,b,i,j))
        else:
            x,y,p,q=out[-1]
            out[-1]=(x,max(y,b),p or (a==x and i),(q and y>=b) or (j and b>=y))
    return out


def contains(region,h):
    x,y,i,j=region
    return (x<h or (i and h==x)) and (h<y or (j and h==y))


def generate(n,D,a,b,h):
    return tuple(sum(1<<i for i in range(n) if a+i*h<=t<b+i*h) for t in range(D))


def solve(mask,n):
    pieces=list(branches(mask,n))
    intervals=union(r for r,_,_ in pieces)
    witnesses=[]
    for region in intervals:
        l,u,i,j=region
        for h in [(l+u)/2]+([l] if i else [])+([u] if j else []):
            if not any(mask):
                a=F(-5)-max(F(0),(n-1)*h)
                b=a+1
            else:
                U,V=next((x,y) for s,x,y in pieces if contains(s,h))
                a=min([t-k*h for t,k in U]+[t-k*h-1 for t,k in V])
                b=min([a+4]+[t-k*h for t,k in V])
            assert 1<=b-a<=4 and generate(n,len(mask),a,b,h)==mask
            witnesses.append((a,b,h))
    return intervals,witnesses


def display(intervals):
    return ' '.join(('[' if i else '(')+str(a)+','+str(b)+(']' if j else ')') for a,b,i,j in intervals)


def fixed(n,D,h):
    # Enumerate both endpoints via the ordered sample times.
    # Moving a right up to the first included point or b-1 preserves a feasible
    # mask as long as b is moved to the next cool point or a+4.
    times=sorted({t-i*h for i in range(n) for t in range(D)})
    # Enumerate a's at and between all sample and width boundary crossings.
    wall=sorted({x-w for x in times for w in [0,1,4]})
    options={tuple([0]*D)}
    for a in wall+[(x+y)/2 for x,y in zip(wall,wall[1:])]:
        for b in [a+1,a+4]+[z for z in times if a+1<=z<=a+4]:
            options.add(generate(n,D,a,b,h))
    return options


def audit():
    n,D=3,4
    # Intersections of adjacent linear sample or shifted sample lines.
    pts=sorted({F(t-s+v-w,i-j) for t,s,i,j,v,w in product(range(D),range(D),range(n),range(n),[0,1,4],[0,1,4]) if i!=j}|{F(-8),F(8)})
    grid=sorted(pts+[(x+y)/2 for x,y in zip(pts,pts[1:])])
    by_h={h:fixed(n,D,h) for h in grid}
    groups=Counter()
    table=[]
    for mask in product(range(8),repeat=D):
        intervals,_=solve(mask,n)
        assert all(a in pts and b in pts for a,b,_,_ in intervals)
        for h in grid:
            assert any(contains(r,h) for r in intervals)==(mask in by_h[h]),(mask,h)
        groups[len(intervals)]+=1
        table.append([' '.join(map(str,mask)),display(intervals)])
    with open('four_day.csv','w',newline='') as f:
        csv.writer(f,lineterminator='\n').writerows([['masks','intervals'],*table])
    print('3x4 masks',sum(groups.values()),'critical slopes',len(pts),'probes',len(grid),
          'total comparisons',sum(groups.values())*len(grid),'components',dict(groups))

def integer_patterns(n,D):
    result=set()
    for h,w in product(range(-8,9),range(1,5)):
        for a in range(1-w-max(0,h*(n-1)),D-min(0,h*(n-1))):
            result.add(generate(n,D,a,a+w,h))
    return result


def details(mask,n,patterns):
    intervals,witnesses=solve(mask,n)
    integer=mask in patterns
    assert not integer or intervals
    assert all(not contains(r,0) for r in intervals)
    signs={1 if a>=0 else -1 for a,b,i,j in intervals}
    direction={(): 'none',(-1,):'west',(1,):'east',(-1,1):'either'}[tuple(sorted(signs))]
    return [int(integer),int(bool(intervals)),direction,display(intervals),
            ' '.join('|'.join(map(str,v)) for v in witnesses)]


HEADER=['integer','real','direction','intervals','witnesses']


def exhaustive():
    n,D=3,5
    ints=integer_patterns(n,D)
    # All candidates with every day occupied.
    counts=Counter()
    examples={}
    with open('handoffs.csv','w',newline='') as f:
        writer=csv.writer(f,lineterminator='\n')
        writer.writerow(['masks','ordered',*HEADER])
        for mask in product(range(1,8),repeat=D):
            if any(all(v&(1<<i) for v in mask) for i in range(n)):continue
            single,order,_=pattern(mask,n)
            if not single:continue
            result=details(mask,n,ints)
            integer,real,dir=result[:3]
            writer.writerow([' '.join(map(str,mask)),int(order),*result])
            for tag in (['all','ordered'] if order else ['all']):
                counts[tag,'total']+=1
                counts[tag,'real']+=real
                counts[tag,'integer']+=integer
                counts[tag,dir]+=1
            if order and not integer:examples.setdefault(real,(mask,result))
    print('3x5',dict(counts))
    print('ordered first real-only and impossible',examples)


def observed():
    with open('fits.csv','w',newline='') as f:
        w=csv.writer(f,lineterminator='\n')
        w.writerow(['site','start','ordered','masks',*HEADER])
        for r in csv.DictReader(open('events.csv')):
            if [r[k] for k in ['panel','detector','cut_centi','edge','supported']]!=['all','mean','0','0','1']:continue
            m=tuple(map(int,r['masks'].split()))
            if sum(any(x&(1<<i) for x in m) for i in range(6))<3:continue
            result=details(m,6,integer_patterns(6,len(m)))
            assert result[0]==bool(r['pulse'])
            print('field',r['site'],r['start'],result)
            w.writerow([r['site'],r['start'],r['ordered'],r['masks'],*result])


if __name__=='__main__':
    audit()
    exhaustive()
    import sys
    if '--field' in sys.argv:observed()
