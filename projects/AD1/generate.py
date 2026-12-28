"""Construct exact synthetic reciprocal-coordinate profiles on a thirds lattice."""
from fractions import Fraction as F
from itertools import product
import math,csv,io,gzip

def pmf(x,w):
    return {3*k:F(m,sum(w)) for k,m in zip(x,w)}

def dilation(q,law):
    assert all(int(k*q)==k*q for k in law)
    return {int(k*q):v for k,v in law.items()}

def convolution(*laws):
    result={0:F(1)}
    for law in laws:
        nxt={}
        for x,a in result.items():
            for y,b in law.items():
                nxt[x+y]=nxt.get(x+y,0)+a*b
        result=nxt
    return result

delta=pmf([0],[1])
J=pmf(range(-2,3),[1,4,6,4,1])
J2=convolution(J,J)
J3=convolution(J2,J)
H=pmf([-1,2],[2,1])
components={'zero':delta,'J':J,'J2':J2,'P1':pmf([-3,0,3],[1,16,1]),'P2':pmf([-3,0,3],[2,14,2]),
            'H':H,'uniform':pmf(range(-2,3),[1]*5)}
def cases():
    for i,(s,k,a,b) in enumerate(product(['zero','J2','H'],[1,2,3],components,components),1):
        yield str(i),[s,k,a,b],components[s],[J,J2,J3][k-1],components[a],components[b]
    yield 'two0',[],dilation(6,J),J2,delta,J2
    yield 'two1',[],delta,J2,dilation(3,J),convolution(J2,dilation(2,J))
    third=dilation(F(1,3),J)
    yield 'sharp0',[],delta,J3,third,delta
    yield 'sharp1',[],delta,J,third,dilation(F(1,3),J2)

if __name__=='__main__':
    with gzip.GzipFile('profiles.csv.gz','wb',mtime=0) as raw,io.TextIOWrapper(raw,encoding='utf8') as f:
        w=csv.writer(f,lineterminator='\n')
        w.writerow(['id','q','first','denominator','numerators'])
        for i,_,s,k,a,b in cases():
            for q in range(1,6):
                law=J2 if q in [1,5] else convolution(s,k if q==3 else J2,dilation(q,b if q==3 else a))
                assert sum(law.values())==1 and sum(x*p for x,p in law.items())==0
                den=math.lcm(*(p.denominator for p in law.values()))
                masses=' '.join(str(int(den*law.get(x,0))) for x in range(min(law),max(law)+1))
                w.writerow([i,q,min(law),den,masses])
