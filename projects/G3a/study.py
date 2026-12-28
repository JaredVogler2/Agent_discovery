"""Exact missing-day bounds, exhaustive checks and predefined station analysis."""
import calendar
import csv
from collections import defaultdict
from fractions import Fraction as Q
from itertools import product
from pathlib import Path

HERE = Path(__file__).resolve().parent
PRIMARY = tuple(17+36*j for j in range(10))
DESIGNS = {'primary': (PRIMARY, 2), 'cluster': (tuple(range(177,187)), 2),
           'thirty': (tuple(5+12*j for j in range(30)), 2), 'single': ((177,), 2),
           'lower_threshold': (PRIMARY, 1)}


def longest(s):
    return max(map(len, s.split('W')))


def cover(s, limit):
    # Greedy piercing of windows of length limit+1 by unknown wet days.
    chosen = []
    last_wet = last_unknown = -1
    for i, token in enumerate(s):
        if token == 'W':
            last_wet = i
        elif token == '?':
            last_unknown = i
        if i-last_wet > limit:
            if last_unknown < i-limit:
                return None
            chosen.append(last_unknown)
            last_wet = last_unknown
    return chosen


def solve(s, k):
    gaps = [i for i,t in enumerate(s) if t == '?']
    assert 0 <= k <= len(gaps)
    # First feasible limit.
    left, right = -1, len(s)
    while right-left > 1:
        mid = (left+right)//2
        marks = cover(s,mid)
        if marks is not None and len(marks) <= k:
            right = mid
        else:
            left = mid
    low = right
    wet = set(cover(s,low))
    wet.update([i for i in gaps if i not in wet][:k-len(wet)])

    # Longest wet-free interval within the missing-dry budget.
    start = missing = best_start = high = 0
    for i,t in enumerate(s):
        if t == 'W':
            start, missing = i+1, 0
            continue
        missing += t == '?'
        while missing > len(gaps)-k:
            missing -= s[start] == '?'
            start += 1
        if i+1-start > high:
            best_start, high = start, i+1-start
    outside = [i for i in gaps if not best_start <= i < best_start+high]
    witnesses = []
    for target, chosen in [(low, wet), (high, set(outside[:k]))]:
        assert len(chosen) == k and chosen.issubset(gaps)
        full = ''.join(('W' if i in chosen else 'D') if t == '?' else t
                       for i,t in enumerate(s))
        assert longest(full) == target
        witnesses.append(' '.join(map(str, sorted(chosen))))
    return low, high, *witnesses


def slope(years, intervals):
    n = len(years)
    weights = [n*y-sum(years) for y in years]
    denom = sum(w*y for w,y in zip(weights,years))
    return tuple(Q(10*sum(w*pair[int((w<0) ^ upper)] for w,pair in zip(weights,intervals)),
                   denom) for upper in (False, True))


def test():
    count = schedules = 0
    examples = []
    for n in range(1,10):
        for pattern in product('DW?', repeat=n):
            s = ''.join(pattern)
            reference = defaultdict(list)
            for assignment in product('DW', repeat=s.count('?')):
                remaining = iter(assignment)
                line = ''.join(next(remaining) if t=='?' else t for t in s)
                reference[assignment.count('W')].append(longest(line))
                schedules += 1
            for k, values in reference.items():
                result = solve(s,k)[:2]
                assert result == (min(values),max(values))
                count += 1
                if n == 3:
                    examples.append((result, values))
    triples = 0
    for case in product(examples, repeat=3):
        bounds, values = zip(*case)
        # Formula for 10 times the regression slope at years 0,1,3.
        scores = [10*(-4*a-b+5*c) for a,b,c in product(*values)]
        assert slope([0,1,3],bounds) == (Q(min(scores),14),Q(max(scores),14))
        triples += 1
    print('Annual cases, completions, slope triples', count, schedules, triples)


def experiment():
    by_station = defaultdict(list)
    with (HERE/'inputs/years.csv').open() as f:
        for row in csv.DictReader(f):
            y, series = int(row['year']), row['categories']
            if not series:
                assert int(row['excluded_days']) > 0
                continue
            assert len(series)==365+calendar.isleap(y) and set(series)<={'0','1','2'}
            by_station[row['station']].append((y,series))
    assert len(by_station) == 6
    annual = [['station','design','year','wet','k','truth','free_min','free_max',
               'fixed_min','fixed_max','wet_offsets_min','wet_offsets_max']]
    trends = [['station','design','years','truth','free_min','free_max','fixed_min',
               'fixed_max','free_width','fixed_width','free_cross','fixed_cross']]
    for design,(mask,threshold) in DESIGNS.items():
        crossed = improved = eligible = 0
        for station, records in sorted(by_station.items()):
            years, actual, free, fixed = [], [], [], []
            for y, series in records:
                full = ''.join('W' if int(t)>=threshold else 'D' for t in series)
                wet = full.count('W')
                view = ''.join('?' if i in mask else t for i,t in enumerate(full))
                k = wet - view.count('W')
                low,high,a,b = solve(view,k)
                l,h = longest(view.replace('?','W')),longest(view.replace('?','D'))
                truth = longest(full)
                assert l <= low <= truth <= high <= h
                if design=='single':
                    assert low==truth==high
                annual.append([station,design,y,wet,k,truth,l,h,low,high,a,b])
                years.append(y)
                actual.append((truth,truth))
                free.append((l,h))
                fixed.append((low,high))
            if len(years) < 20:
                continue
            eligible += 1
            truth = slope(years,actual)[0]
            l,h = slope(years,free)
            low,high = slope(years,fixed)
            assert l <= low <= truth <= high <= h
            crossed += low < 0 < high
            improved += high-low < h-l
            trends.append([station,design,len(years),truth,l,h,low,high,h-l,high-low,
                           int(l<0<h),int(low<0<high)])
        print(design,'eligible, strict ambiguity, improvement',eligible,crossed,improved)
    for name,rows in [('annual',annual),('trends',trends)]:
        with (HERE/(name+'.csv')).open('w', newline='') as f:
            csv.writer(f,lineterminator='\n').writerows(rows)


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError('Enable assertions')
    test()
    experiment()
