"""AA4 tight-height ribbon feasibility, plus independent endpoint LP."""
import csv
from math import acos,atan,hypot,radians,degrees,sin,cos
from scipy.optimize import linprog
import numpy as np
from cycles import load,families

thick=.04
slope=.5
beta=1-thick/slope

def widths(bits,r):
    return [.25*(r if flag=='1' else 1) for flag in bits]

def threshold(pattern,r):
    limits=[]
    for direction,own,cross,words in families(*pattern):
        b=widths(cross,r)
        gaps=[(v+b[(i+1)%len(b)])/2 for i,v in enumerate(b)]
        for u in gaps:
            limits.append((degrees(acos(u)),'pack',0,u))
        for w,word in zip(widths(own,r),words):
            for i,u in enumerate(gaps):
                if word[i]!=word[(i+1)%len(word)]:
                    lim=degrees(acos(u/hypot(w,beta))-atan(w/beta))
                    limits.append((lim,direction,w,u))
    return min(limits)

def contact_lp(pattern,r,angle):
    # Project four corners of each crossed strip intersection onto the own axis.
    co,si=cos(radians(angle)),sin(radians(angle))
    status=[]
    for _,own,cross,words in families(*pattern):
        b=widths(cross,r)
        if any((u+v)/2>co for u,v in zip(b,b[1:]+b[:1])):
            return False
        for w,word in zip(widths(own,r),words):
            m=len(word)
            spans=[]
            for j,bit in enumerate(word):
                corners=[j+(u*si+v)/co for u in (-w/2,w/2) for v in (-b[j]/2,b[j]/2)]
                spans.append((min(corners),max(corners),1 if bit=='1' else -1))
            x=sorted({z%m for a,b0,_ in spans for z in [a,b0]})
            eye=np.eye(len(x))
            A=[]; h=[]
            for i,z in enumerate(x):
                d=z-x[i-1]+(m if i==0 else 0)
                for v in [1,-1]:
                    A.append(v*(eye[i]-eye[i-1]))
                    h.append(slope*d)
                for lo,hi,sign in spans:
                    if any(lo-1e-12<=z+shift<=hi+1e-12 for shift in [-m,0,m]):
                        A.append(-sign*eye[i])
                        h.append(-thick/2)
            result=linprog(np.zeros(len(x)),A,h,bounds=(-thick/2,thick/2),
                           options={'primal_feasibility_tolerance':1e-9})
            assert result.status in (0,2)
            status.append(result.success)
    return all(status)

if __name__=='__main__':
    with open('angles.csv','w') as f:
        wr=csv.writer(f,lineterminator='\n')
        wr.writerow(['p','q','cell','angle_deg','family','travel','crossed_mean','uniform','below','above'])
        for p,q,tag,*pattern in load():
            angle,kind,w,u=threshold(pattern,p/q)
            same=threshold(pattern,1.)[0]
            result=['','']
            if (p,q)==(2,1):
                result=[int(contact_lp(pattern,p/q,angle+v)) for v in [-.0001,.0001]]
                assert result==[1,0]
            if tag=='A':
                a,control=angle,same
            else:
                assert a<angle and control==same
            wr.writerow([p,q,tag,f'{angle:.10f}',kind,w,u,f'{same:.10f}',*result])
