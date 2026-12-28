"""Search shared-shift and nominal controls. Reuse identical anchor optimization."""
import math,csv
from model import Q,mix,merge,clip,data,lo,hi,pairwise,compute,segment
from search import search

def envelope(p,q,x,w,lab,ref,rho=0):
    t,a,s,b,r=p
    T,A,S,B,R=q
    z=clip(a-w*s-lab,A-w*S-lab,a+w*s+lab,A+w*S+lab,x)
    if z is None:return
    l,u=z
    def ends(z):
        h=mix(r,R,z)
        d=(1-rho)*abs(h-ref)+rho*h+lab
        v=mix(b,B,z)
        return v-d,v+d
    l1,l2=ends(l)
    u1,u2=ends(u)
    return (mix(t,T,l),mix(t,T,u)),(min(l1,u1),max(l2,u2))

def catalog(w,ref):
    parts={}
    for p,q in pairwise(data()):
        a,b=[segment(t,w,20) for t in (p,q)]
        x0=max(600,5*math.ceil(min(a[1],b[1])/5))
        x1=min(11500,math.floor(max(a[2],b[2])))
        for x in range(x0,x1+1,5):
            val=envelope(p,q,x,w,20,ref)
            if val:parts.setdefault(x,[]).append(val)
    return {x:(merge(c for c,m in vals),merge(m for c,m in vals)) for x,vals in parts.items()}

if __name__=='__main__':
    nom=compute(0)
    with open('catalog.csv','w') as f,open('triples.csv','w') as g:
        out=csv.writer(f,lineterminator='\n')
        out.writerow(['mode','w','ref','eligible','disconnected','gaps','score','span'])
        selected=csv.writer(g,lineterminator='\n')
        selected.writerow(['mode','w','ref','x','m'])
        def report(mode,w,ref,wide):
            ys=[len(b) for x,(t,b) in wide.items() if x in nom and t[0][0]>lo and t[-1][1]<hi]
            n,c,k=len(ys),sum(x>1 for x in ys),sum(ys)-len(ys)
            best=None
            if mode=='shared' or not w:
                n2,k2,_,best=search(w,nom,wide)
                assert (n,k)==(n2,k2)
            out.writerow([mode,w,ref,n,c,k,-best[0] if best else '',best[1] if best else ''])
            f.flush()
            return best
        for w in (Q(1),Q(1,2),Q(0)):
            winners=[]
            for ref in range(20,121,20):
                best=report('shared',w,ref,catalog(w,ref))
                if best:winners.append((*best,ref))
            if winners:
                _,_,pairs,ref=min(winners)
                selected.writerows(['shared',w,ref,x,m] for x,m in pairs)
                g.flush()
        for w in map(lambda j:Q(j,4),range(5)):
            best=report('independent',w,'',compute(w) if w else nom)
            if best:selected.writerows(['nominal',w,0,x,m] for x,m in best[2])
