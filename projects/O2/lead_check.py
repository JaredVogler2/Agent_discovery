"""Independent primary pressure-grid audit by exhaustive filling of nine gaps."""
from functools import cache
from itertools import product,groupby
from fractions import Fraction as Q
from math import ceil
import csv,sys

def transitions(word):
    return sum(a!=b for a,b in zip(word,word[1:]))

def longest(word):
    return max((sum(1 for _ in run) for bit,run in groupby(word) if bit),default=0)

@cache
def extrema(sample):
    # Extremizing over profiles with at most k pairs needs only uniform gap states.
    choices=[]
    for fill in product([False,True],repeat=9):
        segments=[v for pair in zip(sample,fill) for v in pair]+[sample[-1]]
        k=(transitions(segments)-transitions(sample))//2
        y=cur=0
        for i,bit in enumerate(segments):
            cur=cur+(49 if i%2 else 1) if bit else 0
            y=max(y,cur)
        choices.append((k,y))
    return [(min(t),max(t)) for budget in range(10)
            for t in [[y for k,y in choices if k<=budget]]]

def profiles(year):
    panels=[[],[]]
    for r in csv.DictReader(open(f'raw{year}.csv')):
        dense=[Q(v)<60 for v in r['oxygen'].split()]
        assert len(dense)==451
        sparse=tuple(dense[::50])
        y=longest(dense)
        k=(transitions(dense)-transitions(sparse))//2
        e=extrema(sparse)
        s=next(j for j,(lo,hi) in enumerate(e) if lo<=y<=hi)
        assert s<=k
        panels[int(any(sparse))].append((k,s,y,e))
    return panels

def main():
    cuts=[]
    for g,records in enumerate(profiles(2007)):
        m=len(records)
        rank=ceil(Q(9*(m+1),10))
        ks=[sorted(v[i] for v in records)[rank-1] if rank<=m else 999 for i in (0,1)]
        cuts.append(ks)
        print('2007 group',g,m,rank,*ks)
    if sys.argv[1]=='2007':return
    assert sys.argv[1]=='2016'
    for g,panel in enumerate(profiles(2016)):
        for cut in cuts[g]:
            width=covered=0
            for k,s,y,e in panel:
                a,b=e[min(9,cut)]
                width+=2*(b-a)
                covered+=a<=y<=b
            print('2016 group',g,'cut',cut,'n',len(panel),'covered',covered,'mean width',width/len(panel))

if __name__=='__main__':main()
