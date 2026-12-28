"""Synthetic circular J2 node closure. No measured element inputs."""
from functools import lru_cache
import csv,math
from mpmath import mp,iv
mp.dps=55
iv.dps=45
K=20_000_000
BANDS=(0,100,2000) # multiples of 1e-9 rev/day
LIMIT=1e-5

def factor(m):
    return (m.mpf(3)/2)*(m.mpf(108262668)/10**11)*(m.mpf(6378137)/1000)**2 * (
        (2*m.pi/86400)**2/(m.mpf(3986004418)/10000))**(m.mpf(2)/3)

CF=float(factor(mp))
def estimate(n,c,b,j2):
    j=(CF if j2 else 0)*n**(7/3)
    h=4*c*c-1
    t=433/(n+h*j)
    for _ in range(4):
        x=b*t/(30*n)
        avg=math.expm1((10/3)*math.log1p(x))/((10/3)*x) if x else 1
        g=t*j*avg
        t-=(t*(n+b*t/60)+h*g-433)/(n*(1+x)+h*j*(1+x)**(7/3))
    return t,t*1.00273790935+c*g

def rates(m,n,c,b,j,t):
    x=b*t/(30*n)
    power=m.mpf(10)/3
    jtot=t*j*n**(m.mpf(7)/3)*(((1+x)**power-1)/(power*x) if b>0 else 1)
    return t*(n+b*t/60)+(4*c*c-1)*jtot,t*(m.mpf(100273790935)/10**11)+c*jtot

@lru_cache(None)
def certified(k,angle,residual,b9,j2):
    '''Tightly bracket event time with interval integral evaluations.'''
    num=13_500_000_000+k*100+residual
    n=mp.mpf(num)/10**9
    c=mp.cos(mp.pi*angle/180000000)
    b=mp.mpf(b9)/10**9
    j=factor(mp) if j2 else 0
    t=mp.mpf(estimate(float(n),float(c),float(b),j2)[0])
    for _ in range(3):
        nt=n+b*t/30
        t-=(rates(mp,n,c,b,j,t)[0]-433)/(nt+j*nt**(mp.mpf(7)/3)*(4*c*c-1))
    u,L=rates(mp,n,c,b,j,t)
    args=(iv,iv.mpf(num)/10**9,iv.cos(iv.pi*angle/180000000),iv.mpf(b9)/10**9,factor(iv) if j2 else 0)
    lo,Llo=rates(*args,iv.mpf(str(t-mp.mpf('1e-24'))))
    hi,Lhi=rates(*args,iv.mpf(str(t+mp.mpf('1e-24'))))
    assert lo<433 and hi>433
    assert Llo>iv.mpf(str(L-mp.mpf('2e-24'))) and Lhi<iv.mpf(str(L+mp.mpf('2e-24')))
    assert abs(abs(L-30)-mp.mpf('1e-5'))>mp.mpf('1e-22')
    assert abs(u-433) < mp.mpf("1e-38")
    return L-30,abs(u-433)

@lru_cache(None)
def limits(angle,residual,b9,j2):
    c=math.cos(math.pi*angle/180000000)
    result=[]
    for sign in (1,-1):
        lo,hi=0,K
        while lo<hi:
            k=(lo+hi)//2
            n=(13_500_000_000+k*100+residual)*1e-9
            error=estimate(n,c,b9*1e-9,j2)[1]-30
            if error>sign*LIMIT:lo=k+1
            else:hi=k
        target=sign*mp.mpf('1e-5')
        err=lambda k:certified(k,angle,residual,b9,j2)[0]
        while lo and err(lo-1)<target:lo-=1
        while lo<K and err(lo)>target:lo+=1
        assert 0<lo<K and err(lo-1)>target>err(lo)
        result.append(lo)
    assert result[0]<result[1]
    return tuple(result)

def save(name,headers,rows):
    with open(name+'.csv','w') as f:
        w=csv.writer(f,lineterminator='\n')
        w.writerow(headers.split())
        w.writerows(rows)

def cases():
    return [(d,s) for d in range(21,160) for s in (-1,1)]

def raw():
    save('grid','d sign first_k last_k base_n_nano increment_n_nano residual_n_nano residual_i_micro',
         [[d,s,0,K-1,13500000000,100,4,s*49] for d,s in cases()])

def analyze():
    edges=[]
    counts=[]
    for mode in ('both','inclination','motion','no_J2','center'):
        j2=mode!='no_J2'
        for d,s in cases():
            ad=d*10**6
            a=ad+s*49 if mode!='center' else ad
            r=4 if mode!='center' else 0
            b=a if mode=='motion' else ad
            u=r if mode=='inclination' else 0
            if not j2:a=b=0
            for B in BANDS:
                original=limits(a,r,0,j2),limits(a,r,B,j2)
                rounded=limits(b,u,0,j2),limits(b,u,B,j2)
                edges.append([mode,d,s,B,*original[0],*original[1],*rounded[0],*rounded[1]])
                for direction,P,Q,z1,z2 in [('lose',original,rounded,(a,r),(b,u)),('gain',rounded,original,(b,u),(a,r))]:
                    begin,end=P[0][0],P[1][1]
                    left,right=Q[1][0],Q[0][1]
                    spans=[(begin,min(end,left)),(max(begin,right),end)]
                    eligible=[k for i,j in spans for k in range(i,j)]
                    if not eligible:continue
                    def margin(k):
                        m1=[certified(k,*z1,v,j2)[0] for v in (0,B)]
                        m2=[certified(k,*z2,v,j2)[0] for v in (0,B)]
                        limit=mp.mpf('1e-5')
                        assert m2[0]*m2[1]>0
                        gap=min(limit-max(map(abs,m1)),min(map(abs,m2))-limit)
                        assert gap>0
                        return gap,[-k,*m1,*m2]
                    gap,res=max(map(margin,eligible))
                    counts.append([mode,d,s,B,direction,len(eligible),-res[0],mp.nstr(gap,20),*[mp.nstr(v,20) for v in res[1:]]])
    save('edges','mode d sign B_nano initial_lo initial_hi final_lo final_hi rounded_initial_lo rounded_initial_hi rounded_final_lo rounded_final_hi',edges)
    save('switches','mode d sign B_nano direction count best_k margin pass0 passB fail0 failB',counts)
    for mode in ('both','inclination','motion','no_J2','center'):
        for B in BANDS:
            for direction in ('lose','gain'):
                items=[row for row in counts if row[0]==mode and row[3]==B and row[4]==direction]
                print(mode,B,direction,sum(row[5] for row in items),max(items,key=lambda row:mp.mpf(row[7]),default=[]))
    print('certified event checks',certified.cache_info())
    vals=[certified(k,angle,r,b,j2) for angle in (21000000,90000000,159000000) for r in (0,4)
          for b in BANDS for k in (0,K-1) for j2 in (True,False)]
    print('corner checks, max event residual',len(vals),mp.nstr(max(v for _,v in vals),5))

if __name__=='__main__':
    raw()
    analyze()
