"""Exact centered lattice masses with a common final continuous smoothing kernel."""
from generate import convolution,dilation
from fractions import Fraction as F
from mpmath import mp
import csv
mp.dps=60

def uniform(n):
    return {F(2*i+1-n,2):F(1,n) for i in range(n)}

def variance(law):
    return sum(x*x*p for x,p in law.items())

def check(law):
    assert sum(law.values())==1
    for x,p in law.items():
        assert x.denominator==1 and law[-x]==p
        if x>0:assert law[x-1]>=p

def harmonic(law):
    t=mp.mpf(1)/64
    W=mp.mpf(2*int(max(law)))+mp.mpf('1.5')
    # Continuous smoothing is Uniform(-1/2,1/2) plus two Uniform(-1/8,1/8).
    phi=sum(mp.cos(t*int(x))*p.numerator/p.denominator for x,p in law.items())
    phi*=mp.sinc(t/2)*mp.sinc(t/8)**2
    D=(1-phi**2)/t**2
    return D,D/(1-t**2*W**2/12)

K=convolution(*(uniform(i) for i in [2,3,4]))
P=uniform(5)
Q={x:F(1,10) if abs(x)>1 else F(1,5) for x in range(-3,4)}

def contrast(a,b,c):return (12*b-7*a-5*c)/108

if __name__=='__main__':
    with open('curves.csv','w') as f:
        out=csv.writer(f,lineterminator='\n')
        out.writerow(['world','q','position','mass'])
        widths=[]
        for i,(A,B) in enumerate([(P,Q),(Q,P)]):
            laws=[K,convolution(K,dilation(2,A)),convolution(K,dilation(3,B)),convolution(K,dilation(4,A)),K]
            for q,law in enumerate(laws,1):
                check(law)
                for x,p in sorted(law.items()):out.writerow((i,q,x,p))
            breadth=[1/law[0] for law in laws]
            widths.append(breadth)
            print('world',i,'breadths',' '.join(map(str,breadth)))
            exact=contrast(*(variance(law)+F(1,12)+F(1,96) for law in laws[1:4]))
            assert exact==variance(B)-variance(A)
            l,h=zip(*(harmonic(law) for law in laws[1:4]))
            lo=contrast(h[0],l[1],h[2])-mp.mpf(1)/9
            hi=contrast(l[0],h[1],l[2])+mp.mpf(1)/9
            print('estimate',exact,'frequency certificate',mp.nstr(lo,12),mp.nstr(hi,12))
            assert (lo>0 if i==0 else hi<0)
        assert widths[0]==widths[1]
