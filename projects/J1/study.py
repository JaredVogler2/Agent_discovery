"""Sharp MAXC sets, matched USGS histograms and paired synthetic rounding tests."""
import csv
from collections import Counter,defaultdict
from decimal import Decimal,ROUND_FLOOR
from itertools import product
from math import exp,log10,floor,sqrt
from pathlib import Path
from random import Random
from statistics import NormalDist

HERE = Path(__file__).resolve().parent


def save(name,rows):
    with (HERE/name).open('w',newline='') as f:
        csv.writer(f,lineterminator='\n').writerows(rows)


def codes(values):
    return ' '.join(map(str,values))


def histogram(counter):
    return ' '.join(f'{i}={counter[i]}' for i in sorted(counter) if counter[i])


def mode(v):
    return v.index(max(v))


def feasible(fixed,boundary,j):
    # boundary[i] may be assigned to bin i or i+1. Maximize j first.
    target = fixed[j]+(boundary[j-1] if j else 0)+(boundary[j] if j<len(boundary) else 0)
    if target==0:
        return False
    carry = 0
    for i,value in enumerate(fixed):
        if i==j:
            assert carry==0
            continue
        room = target-int(i<j)-value-carry
        if room<0:
            return False
        movable = boundary[i] if i<len(boundary) and i+1!=j else 0
        carry = max(0,movable-room)
    return not carry


def support(fixed,boundary):
    return [i for i in range(len(fixed)) if feasible(fixed,boundary,i)]


def global_modes(fixed,boundary):
    left = [a+b for a,b in zip(fixed,boundary+[0])]
    right = [a+b for a,b in zip(fixed,[0]+boundary)]
    return mode(left),mode(right)


def verify():
    rows = [['fixed','boundary','modes','left','right']]
    missed = holes = 0
    for vector in product(range(3),repeat=9):
        if not any(vector):
            continue
        fixed,boundary = list(vector[:5]),list(vector[5:])
        expected = set()
        for r in product(*(range(x+1) for x in boundary)):
            v = fixed.copy()
            for i,num in enumerate(r):
                v[i]+=boundary[i]-num
                v[i+1]+=num
            expected.add(mode(v))
        actual = support(fixed,boundary)
        assert actual==sorted(expected)
        left,right = global_modes(fixed,boundary)
        missed += bool(expected-{left,right})
        if len(actual)<actual[-1]-actual[0]+1:
            if not holes:
                print('First hole',fixed,boundary,actual)
            holes+=1
        rows.append([codes(fixed),codes(boundary),codes(actual),left,right])
    save('checks.csv',rows)
    print('Checks, missed, holes',len(rows)-1,missed,holes)


def analyze(stored):
    f,b = Counter(),Counter()
    for cent,count in stored.items():
        i,residue = divmod(cent,10)
        if residue==5:
            b[i]+=count
        else:
            f[i+int(residue>5)]+=count
    low = min(set(f)|set(b))
    high = max(set(f)|{i+1 for i in b})
    fixed = [f[i] for i in range(low,high+1)]
    boundary = [b[i] for i in range(low,high)]
    left,right = global_modes(fixed,boundary)
    return [i+low for i in support(fixed,boundary)],left+low,right+low,sum(boundary)


def argmode(c):
    return min(c,key=lambda i:(-c[i],i))


def simulate():
    rng = Random(20261228)
    rows = [['replicate','direct','stored_right','stored_left','support','ambiguous_records',
             'direct_histogram','stored_histogram']]
    differences = Counter()
    proposals = 0
    for rep in range(1,2001):
        direct,stored = Counter(),Counter()
        accepted = 0
        while accepted<1000:
            x = -log10(1-rng.random())
            proposals += 1
            if rng.random() < 1/(1+exp(-(x-1)/.15)):
                direct[floor(10*x+.5)] += 1
                stored[floor(100*x+.5)] += 1
                accepted += 1
        truth = argmode(direct)
        possible,left,right,amb = analyze(stored)
        assert truth in possible and right in possible and left in possible
        differences[right-truth] += 1
        rows.append([rep,truth,right,left,codes(possible),amb,histogram(direct),histogram(stored)])
    save('simulations.csv',rows)
    n = sum(differences.values())
    p = 1-differences[0]/n
    z = NormalDist().inv_cdf(.975)
    center = (p+z*z/(2*n))/(1+z*z/n)
    half = z*sqrt(p*(1-p)/n+z*z/(4*n*n))/(1+z*z/n)
    print('Proposals',proposals,'shifts in tenths',sorted(differences.items()))
    print('Proportion shifted, Wilson interval, mean shift in magnitude units',
          p,center-half,center+half,sum(i*v for i,v in differences.items())/(10*n))


def rounded(x,policy):
    units = 10*x
    low = int(units.to_integral_value(rounding=ROUND_FLOOR))
    frac = units-low
    if frac==Decimal('.5'):
        return low+int(policy=='up' or (policy=='even' and low%2))
    return low+int(frac>Decimal('.5'))


def field():
    records = defaultdict(list)
    with (HERE/'inputs/events.csv').open() as f:
        for r in csv.DictReader(f):
            if r['decision']=='ok':
                records[r['sequence'],int(r['week'])].append((Decimal(r['mag']),r['magType']))
    hist = [['sequence','subset','week','n','types','ambiguous','stored_histogram','support',
             'stored_left','stored_right','direct_up','direct_down','direct_even']]
    comparisons = [['sequence','subset','early','late','eligible','support','stored_left',
                    'stored_right','direct_up','direct_down','direct_even','opposite','common_reversal']]
    for label in sorted({key[0] for key in records}):
        for subset in ('all','ML'):
            summaries = []
            sizes = []
            for w in (1,2):
                chosen = [(x,t) for x,t in records[label,w] if subset=='all' or t.lower()=='ml']
                sizes.append(len(chosen))
                if not chosen:
                    hist.append([label,subset,w,0]+['']*9)
                    continue
                stored = Counter(int((x*100+Decimal('.5')).to_integral_value(rounding=ROUND_FLOOR))
                                 for x,t in chosen)
                options,left,right,amb = analyze(stored)
                direct = [argmode(Counter(rounded(x,p) for x,t in chosen)) for p in ('up','down','even')]
                assert direct[0] in options
                hist.append([label,subset,w,len(chosen),histogram(Counter(t for x,t in chosen)),
                             amb,histogram(stored),codes(options),left,right,*direct])
                summaries.append((options,left,right,*direct))
            if min(sizes)==0:
                comparisons.append([label,subset,*sizes,0]+['']*8)
                continue
            a,b = summaries
            possible = sorted({i-j for i in a[0] for j in b[0]})
            delta = [i-j for i,j in zip(a[1:],b[1:])]
            assert delta[2] in possible
            comparisons.append([label,subset,*sizes,int(min(sizes)>=30),codes(possible),*delta,
                                int(possible[0]<0<possible[-1]),int(delta[0]*delta[1]<0)])
    save('histograms.csv',hist)
    save('differences.csv',comparisons)
    for subset in ('all','ML'):
        valid = [row for row in comparisons if row[1]==subset and row[4]==1]
        print(subset,'eligible, opposite, common policy reversal',
              len(valid),sum(r[-2] for r in valid),sum(r[-1] for r in valid))


if __name__=='__main__':
    if not __debug__:
        raise RuntimeError('Enable assertions')
    verify()
    field()
    simulate()
