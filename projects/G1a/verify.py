"""Direct enumeration of all registered small calendars and field cross-checks."""
from collections import Counter,defaultdict
from fractions import Fraction as F
from itertools import combinations_with_replacement,product
from prepare import observed
from bounds import endpoints,source_choices,visit_bounds
import csv


def test_heads():
    intervals=list(combinations_with_replacement(range(6),2))
    tested=groups=0
    for mask in range(1,64):
        dates=[t for t in range(6) if mask>>t&1]
        conditional=defaultdict(list)
        for pair in product(intervals,repeat=2):
            days=[t for a,b in pair for t in range(a,b+1)]
            signature=tuple(observed(i,dates) for i in pair)
            conditional[signature].append(F(sum(days),len(days)))
            tested+=1
        free={}
        for signature,truth in conditional.items():
            groups+=1
            tight,loose=visit_bounds(Counter(signature),dates,6)
            assert tight==(min(truth),max(truth))
            # Independently enumerate every arbitrary occupancy on missing days.
            seen=tuple(sum(a<=t<=b for a,b in signature) for t in dates)
            if seen not in free:
                vals=[]
                fixed=sum(t*n for t,n in zip(dates,seen))
                absent=[t for t in range(6) if t not in dates]
                for counts in product(range(3),repeat=len(absent)):
                    den=sum(seen)+sum(counts)
                    if den:
                        vals.append(F(fixed+sum(t*n for t,n in zip(absent,counts)),den))
                free[seen]=min(vals),max(vals)
            assert loose==free[seen]
            assert loose[0]<=tight[0]<=tight[1]<=loose[1]
    print('Six days',tested,'ordered trials',groups,'observed classes')


def test_boxes():
    boxes=list(combinations_with_replacement(range(4),4))
    count=zero=0
    for mask in range(1,16):
        weights=[w if mask>>i&1 else 0 for i,w in enumerate([2,2,3,3])]
        choices={}
        for a,b,c,d in boxes:
            choices[a,b,c,d]=[tuple(range(x,y+1)) for x in range(a,b+1) for y in range(c,d+1)]
        for pair in product(boxes,repeat=2):
            got=endpoints(source_choices(Counter(pair),weights))
            vals=[]
            for left,right in product(*(choices[k] for k in pair)):
                days=left+right
                den=sum(weights[i] for i in days)
                if den==0:
                    assert got is None
                    zero+=1
                    break
                vals.append(F(sum(i*weights[i] for i in days),den))
            else:
                assert got==(min(vals),max(vals))
            count+=1
    print('Four days',count,'ordered box trials',zero,'allow zero sampled exposure')


def field_comparison():
    # Import the independent AI review by running its script, then compare
    # every annual endpoint and midpoint against its separately computed output.
    import independent_review as rev
    checked=set()
    for r in csv.DictReader(open('annual.csv')):
        y,tag=int(r['year']),r['schedule']
        m,src,tight,loose=rev.ranges[y,tag]
        ref,box=rev.ranges[y,'daily'][:2]
        assert F(r['reference'])==ref and F(r['weighted'])==m
        for key,value in zip(['source','weighted','tight','loose'],[box,src,tight,loose]):
            assert [F(r[key+s]) for s in ['_min','_max']]==list(value)
        checked.add((y,tag))
    assert len(checked)==48
    print('Matched',len(checked),'annual rows against independent checker')


if __name__=='__main__':
    test_heads()
    test_boxes()
    field_comparison()
