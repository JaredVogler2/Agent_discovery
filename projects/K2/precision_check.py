"""Independent sign check by bisection of monotone integer code extremes."""
from pathlib import Path
from bisect import bisect_left,bisect_right
from csv import DictReader

def intervals(row,field,bits):
    E,S,L,B,T,M,d=(int(row[k]) for k in 'E S L B T M delta'.split())
    H=E-L-B
    lo,hi=(15*L+(80+d)*H,(79-d)*L+100*H) if field=='S' else (0,0)
    def extremes(i):
        # Use i counting upper bracket units to make the bands increasing.
        if field=='M':return L+i,L+i
        return lo+(80-d)*B+d*i,hi+79*B+d*i
    def code(value):
        if bits is None:return value
        u=extremes(0)[0]
        return (value-u)*(1<<bits)//(extremes(B)[1]-u+1)
    actual=code(int(row[field]))
    start=bisect_left(range(B+1),actual,key=lambda i:code(extremes(i)[1]))
    end=bisect_right(range(B+1),actual,key=lambda i:code(extremes(i)[0]))-1
    if field!='M':start,end=B-end,B-start
    assert L+start<=M<=L+end<=L+B
    return L+start,L+end

def main():
    records=[r for r in DictReader(Path(__file__).with_name('levels.csv').open()) if r['unit']=='km2']
    assert len(records)==320
    for bits in [*range(13),None]:
        signs={}
        for f in 'TSM':
            results={(r['hemisphere'],int(r['month']),int(r['delta']),int(r['year'])):intervals(r,f,bits) for r in records}
            for k,(a,b) in results.items():
                if k[-1]==2006:continue
                p,q=results[(*k[:-1],k[-1]-1)]
                if a>q or p>b:signs.setdefault(f,set()).add(k)
        assert not signs['T']-signs['M']
        for primary in [True,False]:
            seen=[[sum(k[-2]==d and (k[-1]==2008)==primary for k in signs[f]) for d in range(1,11)] for f in 'TSM']
            print(bits,'primary' if primary else 'controls',[sum(s) for s in seen],*[s for s in seen if bits in [0,4,None]])
if __name__=='__main__':main()
