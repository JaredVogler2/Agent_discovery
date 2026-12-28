"""Bound a paired diary difference after balancing chains of overlapping windows."""
import csv,math,sys
from extract import COLUMNS
from math import fsum,sqrt

C=sqrt(2*math.log(40))


def read(name):
    with open(name+'.csv') as f:
        return list(csv.DictReader(f))


def optimum(a,b):
    # Equalize active KKT derivatives by solving a scalar equation.
    lo=min(a)
    hi=lo+C*sqrt(b[a.index(lo)])+1
    for _ in range(80):
        t=(lo+hi)/2
        if fsum(max(0,t-x)**2/z for x,z in zip(a,b))<C*C:
            lo=t
        else:
            hi=t
    w=[max(0,hi-x)/z for x,z in zip(a,b)]
    return [x/fsum(w) for x in w],hi


def main(era):
    rows=read(era+'-chains')
    base=read(era+'-units')
    if not rows:
        print('No retained chains. Sample criterion failed. No optimized estimate.')
        for r in base:
            print(r['scope'],r['pairs'],'unit mean',r[COLUMNS[0]],'bias',r['bias'])
        return
    L=[int(r['weeks']) for r in rows]
    a=[1/n for n in L]
    b=[float(r['b']) for r in rows]
    w,T=optimum(a,b)
    with open(era+'-weights.csv','w',newline='') as dest:
        writer=csv.writer(dest)
        writer.writerow(['index','weight'])
        writer.writerows(enumerate(w))
    with open(era+'-results.csv','w',newline='') as dest:
        writer=csv.writer(dest)
        writer.writerow('design outcome pairs mean bias radius total lower variance2_lower variance4_lower'.split())
        def report(tag,n,v,B,V):
            R=C*sqrt(V)
            values=[v,B,R,B+R,v-B-R,v-B-sqrt(2)*R,v-B-2*R]
            writer.writerow([tag,col,n,*values])
            if tag=='optimal' or col==COLUMNS[0]:
                print(tag,col,n,*[round(x,7) for x in values])
        for col in COLUMNS:
            for method,weight in [('optimal',w),('equal_dates',[n/sum(L) for n in L]),
                                  ('longest',[int(i==0) for i in range(len(L))])]:
                val=fsum(z*float(r[col]) for r,z in zip(rows,weight))
                bias=fsum(z*x for z,x in zip(weight,a))
                variance=fsum(z*z*x for z,x in zip(weight,b))
                n=sum(int(r['pairs']) for z,r in zip(weight,rows) if z>0)
                if method=='optimal':
                    assert abs(bias+C*sqrt(variance)-T)<1e-10
                report(method,n,val,bias,variance)
            for r in base:
                n=int(r['pairs'])
                report(r['scope'],n,float(r[col]),float(r['bias']),1/n)
    print('chain count total active, longest, active dates',len(L),sum(x>0 for x in w),max(L),
          sum(z for x,z in zip(w,L) if x>0))


if __name__=='__main__':
    main(sys.argv[1])
