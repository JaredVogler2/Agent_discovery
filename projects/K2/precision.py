"""Conditional range codes for three alternative releases. Python stdlib."""
from collections import Counter,defaultdict
from itertools import combinations_with_replacement
from analyze import signature,models,bounds,ceil
import csv

def codes(key,M,d,bits,c=80,low=15,high=100):
    E,S,L,B,T=key
    H=E-L-B
    outer_min=low*L+(c+d)*H
    outer_max=(c-d-1)*L+high*H
    u,v=(c-d)*B,(c+d-1)*B
    for name,val,start,end in [('T',T,u,v),('S',S,u+outer_min,v+outer_max),('M',M,L,L+B)]:
        size=end-start+1
        levels=1<<bits
        code=(val-start)*levels//size
        left=start+ceil(code*size,levels)
        right=start+ceil((code+1)*size,levels)-1
        assert start<=left<=val<=right<=end
        if name!='M':
            if name=='S':
                left-=outer_max
                right-=outer_min
            left,right=L+max(0,ceil(c*B-right,d)),L+min(B,((c+d-1)*B-left)//d)
        assert L<=left<=M<=right<=L+B
        if bits==0: assert (left,right)==(L,L+B)
        yield name,code,(left,right)

def reduced():
    groups=0
    for d in (1,2,3):
        samples=[]
        for n in range(8):
            for seq in combinations_with_replacement(range(1,11),n):
                h=[seq.count(j) for j in range(11)]
                samples.append((signature(h,d,6,1),sum(h[:6])))
        for bits in range(13):
            actual=defaultdict(set)
            predicted={}
            for key,m in samples:
                E,S,L,B,T=key
                for name,code,interval in codes(key,m,d,bits,6,1,10):
                    k=E,L,B,name,code
                    actual[k].add(m)
                    assert predicted.setdefault(k,interval)==interval
            for k,(lo,hi) in predicted.items():
                assert actual[k]==set(range(lo,hi+1))
            groups+=len(actual)
    print('reduced groups',groups)

def sign(lo,hi):
    return int(lo>0)-int(hi<0)

def field():
    lookup={}
    for row in csv.DictReader(open('levels.csv')):
        if row['unit']!='km2': continue
        h,m,y,d=row['hemisphere'],int(row['month']),int(row['year']),int(row['delta'])
        key=tuple(int(row[x]) for x in 'ESLBT')
        M=int(row['M'])
        prev={}
        for b in range(13):
            for name,_,interval in codes(key,M,d,b):
                lo,hi=interval
                if b: assert prev[name][0]<=lo<=hi<=prev[name][1]
                prev[name]=interval
                lookup[h,m,y,d,b,name]=interval
        lookup[h,m,y,d,-1,'T']=int(row['local_lo']),int(row['local_hi'])
    assert len(lookup)==320*40
    with open('precision.csv','w') as f:
        w=csv.writer(f,lineterminator='\n')
        w.writerow('panel hemisphere month end delta bits S T M exact_T'.split())
        for panel,years in [('primary',[2008]),('controls',[2007,2009])]:
            for b in range(13):
                counts=Counter()
                for h,m,y,d,b0,n in lookup:
                    if b0!=b or n!='T' or y not in years:continue
                    def change(bits,name):
                        old=lookup[h,m,y-1,d,bits,name]
                        new=lookup[h,m,y,d,bits,name]
                        return sign(new[0]-old[1],new[1]-old[0])
                    S,T,M=(change(b,name) for name in 'STM')
                    exact=change(-1,'T')
                    assert not T or T==exact
                    assert S==change(0,'S')
                    w.writerow([panel,h,m,y,d,b,S,T,M,exact])
                    counts.update(total=1,lost=int(T!=exact),local_only=int(T!=0 and not M))
                    if d>=2:
                        counts.update(direct=int(M!=0),local=int(T!=0),exact=int(exact!=0),
                                      gains=int(not S and T!=0),possible=int(not S and exact!=0))
                print(panel,b,*counts.values())

if __name__=='__main__':
    reduced()
    print('panel bits total lost local_only direct_2plus local_2plus exact_2plus gains_2plus possible_2plus')
    field()
