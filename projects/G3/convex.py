"""Held-out hinge verification for G3. Requires verify.py in this directory."""
import csv
from verify import endpoint


def hinges(x,n):
    def rot(y):
        return (y>>1)|((y&1)<<(n-1))
    a=rot(x)
    b=rot(a)
    c=rot(b)
    m=x.bit_count()
    # At a start, at least three ones iff one pair is full and the other nonempty.
    above3=((x&a)&(b|c))|((x|a)&(b&c))
    j3=(x&a&b&c).bit_count()
    j2=above3.bit_count()+j3
    j1=4*m-(x|a|b|c).bit_count()
    d=x^a
    r=d.bit_count()//2
    if r:
        single=d&rot(d)
        adj=single&rot(single)
        assert j2==2*m-4*r+2*single.bit_count()-adj.bit_count()
        def pure(word):
            # Advance active run ends. Summing their counts from length 4
            # onward yields the number of single-color four-windows.
            starts=word&~rot(word)
            total=0
            length=1
            while starts:
                starts=rot(starts)&word
                length+=1
                if length>=4:total+=starts.bit_count()
            return total
        assert j3==pure(x)
        assert j1==4*m-n+pure(((1<<n)-1)^x)
    else:
        assert (j1,j2,j3)==(3*m,2*m,m)
    return m,r,(j1,j2,j3)


def direct(w):
    a=[(w+w)[i:i+4].count('1') for i in range(len(w))]
    return tuple(sum(max(0,t-j) for t in a) for j in (1,2,3))


def main():
    total=0
    classes=0
    spreads=0
    tight=[0,0]
    with open('hinges.csv','w',newline='') as f:
        out=csv.writer(f,lineterminator='\n')
        out.writerow(['N','M','R','words','min_J1','min_J2','min_J3','max_J1','max_J2','max_J3','low','high'])
        for n in range(18,21):
            obs={}
            for x in range(1<<n):
                m,r,h=hinges(x,n)
                total+=1
                if (m,r) not in obs:
                    obs[m,r]=[1,list(h),list(h)]
                else:
                    row=obs[m,r]
                    row[0]+=1
                    for j,v in enumerate(h):
                        if row[1][j]>v:row[1][j]=v
                        if row[2][j]<v:row[2][j]=v
            assert set(obs)=={(m,r) for m in range(n+1)
                              for r in range(int(0<m<n),min(m,n-m)+1)}
            for (m,r),(cnt,lo,hi) in sorted(obs.items()):
                classes+=1
                spreads+=all(a<b for a,b in zip(lo,hi))
                words=[]
                for j,h in enumerate((lo,hi)):
                    val,base,w=endpoint(n,m,r,j==0)
                    assert len(w)==n and w.count('1')==m
                    assert sum(w[i-1]!=w[i] for i in range(n))==2*r
                    assert list(direct(w))==h
                    assert val==4*m+2*sum(h)
                    tight[j]+=int(base!=val)
                    words.append(w)
                out.writerow([n,m,r,cnt,*lo,*hi,*words])
    assert min(tight)>0
    print('held out words, classes, all hinges varying:',total,classes,spreads)
    print('maximum residual: 0')
    print('tightened J2 lower, upper:',*tight)


if __name__=='__main__':
    main()
