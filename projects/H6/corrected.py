"""Follow-up after the long-bin prediction failed. Keep the original files."""
from classcheck import cases,challenge,extremum,verify,CubicHermiteSpline
from inputs import ROOT,dates,F,product,save
from math import sqrt
import numpy as np
import csv

def corrected(p,q):
    # Formula, outer flank derivative and gap-side derivative.
    if p>=F(1,3):
        if q<=F(1,2):
            return F(1),F(1),F(1)
        return 1+(3*p-1)*(1-q)*(1-2*q),3*p,3*p
    c=(2-sqrt(1-3*q*q/4))/3
    delta=1-3*p
    return 1+delta*(1-2*c),1-delta*(6*c-2)/(4-6*c),3*p

def fractions(p,q,pred):
    count=0
    if p>=F(1,3):
        for a,b in product(range(33),repeat=2):
            if b>24*p:
                continue
            u=F(a,8)-1
            v=F(b,8)-1
            left=1+(1-q)**2*u-q*(1-q)*v
            right=1+(1-q)**2*v-q*(1-q)*u
            center=1-(1-q*q)*(u+v)/4
            assert max(left,right,center)>=pred
            count+=1
    return count

def main():
    with (ROOT/'classes.csv').open() as fp:
        old=list(csv.DictReader(fp))
    for r in old:
        p=F(r['g'])/(F(r['g'])+F(r['H']))
        pred,_,_=corrected(p,F(r['q']))
        assert abs(pred-float(r['LP']))<1e-7
    print('Archived LP',len(old),'passed',flush=True)
    prior={(g,h,q) for g,h,q,_ in cases()}
    rows=[]
    for p,j in product(map(F,['1/20','1/7','1/4','33/100','1/3','34/100','2/5','3/5','4/5','19/20','1']),range(65)):
        h=1/p-1
        q=F(j,64)
        pred,m,v=corrected(p,q)
        x,t=map(lambda z:np.array(z,dtype=float),dates(1,h))
        model=CubicHermiteSpline(t,x,np.array([1,1,m,v,v,m,1,1],dtype=float))
        mind=verify(model,x)
        assert mind>=-1e-9
        best=max(extremum(model,i,float(q),True) for i in (2,4))
        c=(2-sqrt(1-3*q*q/4))/3
        lp,_=challenge(x,t,float(q),c)
        assert abs(best-pred)<1e-9 and abs(lp-pred)<1e-7,(p,q,pred,best,lp)
        rows.append([p,h,q,int((1,h,q) in prior),float(pred),best,mind,lp,fractions(p,q,pred)])
    save('corrected.csv','p H q prior predicted achieved min_derivative LP rational_checks',rows)
    print(len(rows),'rows,',sum(r[3] for r in rows),'regression,',sum(r[-1] for r in rows),'rational checks')
    print('max errors',max(abs(r[4]-r[5]) for r in rows),max(abs(r[4]-r[7]) for r in rows))

if __name__=='__main__':
    main()
