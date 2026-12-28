"""Evaluate proposed family and independently compute selected supports."""
import csv
from support import rounded,interval,values,support

def column_support(n,t,lo,hi):
    # Remove the common minimum, then append a multiset of shorter columns.
    dp=[1]+[0]*t
    for k in range(1,n):
        for v in range(k,t+1):
            dp[v]|=dp[v-k]<<(k*(n-k))
    ans=0
    for b in range(lo,min(hi,t//n)+1):
        ans|=dp[t-n*b]
    return list(values(ans))

def main():
    with open("family.csv","w",newline='') as f:
        w=csv.writer(f,lineterminator='\n')
        w.writerow('q N T b u share lo minH nextH witnessH witnessBin rejected'.split())
        for q in (100,10):
            cases=[]
            for n in range(4,21):
                k=n-1
                for b in range(1,21):
                    for u in range(b+3,(240-b)//k+1):
                        t=b+k*u
                        z=rounded(b,t,q)
                        lo,hi=interval(z,t,q)
                        if min(hi,t//n)!=b:
                            continue
                        a=t-n*b
                        c=a+2*(n-2)
                        sample=[b+1,u-2]+[u]*(k-2)+[u+1]
                        h=sum(y-x for i,x in enumerate(sample) for y in sample[i+1:])
                        assert h==a+2*(k-2) and sum(sample)==t
                        report=rounded(h,n*t,100)
                        rejected=rounded(a,n*t,100)<report<rounded(c,n*t,100)
                        w.writerow([q,n,t,b,u,z,lo,a,c,h,report,int(rejected)])
                        if rejected and z>0 and lo<b:
                            cases.append((t,n,b,u,z,lo,h,report))
            print('family, positive release, multiple possible first entries, bin misses, q=',q,len(cases))
            if cases:
                t,n,b,u,z,lo,h,report=min(cases)
                exact=column_support(n,t,lo,b)
                assert exact==list(values(support(n,t,{1:(lo,b)})[0]))
                assert exact[:2]==[t-n*b,t-n*b+2*(n-2)]
                assert report not in {rounded(a,n*t,100) for a in exact}
                print('first by T,N,b,u,share,lo,H,bin:',*min(cases),'endpoints:',exact[:2],exact[-1])

if __name__=='__main__':
    main()
