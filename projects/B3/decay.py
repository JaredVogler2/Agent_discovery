"""Synthetic interval endpoints, normalized by log(2)."""
import csv
from fractions import Fraction as Q
from itertools import product
from mpmath import mp
from geometry import direct,eliminate,local
mp.dps=65

def quantize(h,n,j):
    times=[]
    for t in range(1,9):
        # Floor of log2 of the exact nth power.
        v=(4*2**t-3*h)**n
        floor=(v.numerator//v.denominator).bit_length()-1
        assert 2**floor<=v<2**(floor+1)
        times.append((n*t-j,n*t+j,floor,floor+int(v!=2**floor)))
    assert all(X<y for x,X,y,Y in times)
    assert all(a[1]<b[0] and a[3]<b[2] for a,b in zip(times,times[1:]))
    return times

def endpoints(h,n,j,band):
    times=quantize(h,n,j)
    lo,hi=(mp.mpf(200)**2/101**2,mp.mpf(200)**2/99**2) if band else (4,4)
    def data(r):
        z=mp.power(2,r/n)
        return [[z**v for v in entry] for entry in times]
    def test(r):
        return direct(data(r),lo,hi)
    def crosscheck(r,expected):
        if h==0 and j==0:
            # Avoid accidental disagreement at exact collinearity.
            z=Q(int(mp.nint(mp.power(2,r)*10**24)),10**24)
            d=[[z**(v//n) for v in row] for row in times]
            a0,a1=(Q(200,101)**2,Q(200,99)**2) if band else (4,4)
            assert direct(d,a0,a1)==local(d,a0,a1)==expected
            return
        d=data(r)
        assert direct(d,lo,hi)==local(d,lo,hi)==expected
    # At truth, verify every exponential box intersects the actual line.
    for x,X,y,Y in data(mp.one):
        b=-mp.mpf(3)*h.numerator/h.denominator
        assert y-4*X-mp.mpf('1e-52')<=b<=Y-4*x+mp.mpf('1e-52')
    def edge(outside):
        inside=mp.one
        assert test(inside) and not test(outside)
        for _ in range(90):
            mid=(inside+outside)/2
            if test(mid): inside=mid
            else: outside=mid
        low,high,cap=eliminate(data(inside),lo,hi)
        assert cap-low>mp.mpf('1e-14') # All simulated endpoints away from strict cut
        return (inside+outside)/2
    if h==0 and not j:
        # All exact boxes, delay exactly two, h=0 is forced.
        left,right=mp.log(lo,2)/2,mp.log(hi,2)/2
    else:
        left,right=edge(mp.mpf('0.01')),edge(mp.mpf('3'))
    margin=mp.mpf('1e-10')
    crosscheck(left-margin,False)
    crosscheck(right+margin,False)
    if left<right:
        crosscheck((left+right)/2,True)
        crosscheck(left+margin,True)
        crosscheck(right-margin,True)
    else: assert left==right==mp.one
    min_delay=max(y-X for x,X,y,Y in times)
    max_delay=min(Y-x for x,X,y,Y in times)
    linear=min_delay<=max_delay
    assert linear or h!=0
    if abs(h)==Q(1,2): assert not linear
    if h==Q(1,64) and n!=128: assert linear==(n==32)
    return left,right,linear

if __name__=='__main__':
    results={}
    with open('endpoints.csv','w') as file:
        writer=csv.writer(file,lineterminator='\n')
        writer.writerow(['h','ticks','anchor_radius_ticks','gain_band','left','right','linear_possible'])
        for h in map(Q,('-1/2','0','1/64','1/2')):
            for n,j,band in product((32,128,1024),(0,1),(0,1)):
                l,r,linear=endpoints(h,n,j,band)
                results[h,n,j,band]=(l,r)
                writer.writerow([h,n,j,band,mp.nstr(l,14),mp.nstr(r,14),int(linear)])
    for (h,n,j,b),(l,r) in results.items():
        for (H,N,J,B),(L,R) in results.items():
            if h==H and n>=N and j<=J and b<=B:
                assert l>=L-mp.mpf('1e-20') and r<=R+mp.mpf('1e-20')
    for h in map(Q,('-1/2','0','1/64','1/2')):
        ratios=[Q(1,1-Q(3,4)*h/2**t) for t in range(1,9)]
        works=all(Q(199,200)**2<=x<=Q(201,200)**2 for x in ratios)
        assert works==(abs(h)<Q(1,2))
        print(h,'max fractional gain change',mp.nstr(max(abs(mp.sqrt(v.numerator/mp.mpf(v.denominator))-1) for v in ratios),12),'mimic',works)
