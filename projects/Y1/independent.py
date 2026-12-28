"""Independent classification by frequency superlevel sets and single-fragment edits."""
import csv,itertools as it
from collections import Counter,defaultdict
raw={int(r[1]):list(map(int,r[-6:])) for r in list(csv.reader(open('Nelson.csv')))[1:]}
possible=[set(),set()]
contiguous=defaultdict(set)
for order in it.permutations(range(4)):
    if order.index(0)<order.index(3):
        possible[order.index(1)>order.index(2)].add(order)
        for i in range(4):
            for j in range(i+1,5):
                contiguous[tuple(sorted(order[i:j]))].add(order)
def classify(rows):
    totals=list(map(sum,rows))
    valid=possible[0]|possible[1]
    for col in zip(*rows):
        for i in range(4):
            subset=tuple(j for j in range(4) if col[j]*totals[i]>=col[i]*totals[j])
            valid.intersection_update(contiguous[subset])
            if not valid:return 0
    return int(bool(valid&possible[0]))+2*int(bool(valid&possible[1]))
for pooled in [False,True]:
    counts=Counter()
    edits=Counter()
    for key in it.combinations(sorted(raw,reverse=True),4):
        R=[raw[i][:] for i in key]
        if pooled:R=[r[:2]+[sum(r[2:5]),r[-1]] for r in R]
        state=classify(R)
        counts[state]+=1
        if state in (1,2):
            found=set()
            for row in R:
                for i,j in it.permutations(range(len(row)),2):
                    if not row[i]:continue
                    row[i]-=1
                    row[j]+=1
                    found.add(classify(R))
                    row[i]+=1
                    row[j]-=1
            edits[(3-state in found or 3 in found,3-state in found)]+=1
    print('pooled',pooled,'states',sorted(counts.items()),'one edit possible/forced',sorted(edits.items()))
