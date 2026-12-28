"""Exact directed pair counts using gap words and reversal/rotation reduction."""
from itertools import accumulate
from collections import Counter
from math import comb
import csv


def tails(total,n,top):
    if n==1:
        if 0<=total<=top:
            yield (total,)
        return
    for head in range(max(0,total-top*(n-1)),min(total,top)+1):
        for suffix in tails(total-head,n-1,top):
            yield (head,)+suffix


def canonical(word):
    # Largest gap first, then lexicographically maximal at any tied start.
    for w in (word,word[::-1]):
        for i,x in enumerate(w):
            if x==word[0] and w[i:]+w[:i]>word:
                return False
    return True


def words(k,h):
    for extra in range(h,h*k+1):
        for suffix in tails(h*k-extra,k-1,extra):
            w=(extra,)+suffix
            if canonical(w):
                yield tuple(x+h for x in w)


def signature(w):
    n=sum(w)
    sites=list(accumulate(w[:-1],initial=0))
    counts=[0]*n
    for i,x in enumerate(sites):
        for y in sites[:i]:
            counts[x-y]+=1
            counts[y-x]+=1
    counts[0]=len(w)
    return bytes(counts)


def update(table,key,w):
    if key in table:
        row=table[key]
        if w[0]<row[0][0]:
            row[0]=w
        if w[0]>row[1][0]:
            row[1]=w
    else:
        table[key]=[w,w]


def result(table):
    def gap(pair):
        return pair[1][0]-pair[0][0]
    small,large=max(table.values(),key=gap)
    return (len(table),sum(gap(row)>0 for row in table.values()),large[0]-small[0],
            ' '.join(map(str,small)), ' '.join(map(str,large)))


def profile(h,k):
    full={}
    short={}
    orbits=mass=0
    for w in words(k,h):
        orbits+=1
        mass+=len({v[i:]+v[:i] for v in (w,w[::-1]) for i in range(k)})
        sig=signature(w)
        update(full,sig,w)
        update(short,sig[:2*h],w)
    assert mass==comb(h*k+k-1,k-1)
    return [h,k,2*h*k,orbits,mass,*result(full),*result(short)]


if __name__=='__main__':
    with open('raw.csv','w',newline='') as f:
        writer=csv.writer(f,lineterminator='\n')
        fields='classes positive maximum small_gaps large_gaps'.split()
        writer.writerow('h k N orbits compositions'.split()+fields+['short_'+x for x in fields])
        for h in range(1,5):
            for k in range(2,12-h):
                writer.writerow(profile(h,k))
                f.flush()
