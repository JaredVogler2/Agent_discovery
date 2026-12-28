"""Validate predictions and retained witnesses over every registered design."""
import csv
import gzip
from itertools import product
from collections import Counter
from enumerate_traces import design, pairs
from capacity import ticks, continuous


def validate_witness(ns,A,a,b,row):
    for field in ('range','edges','peak','trough'):
        seq = row[field+'_trace']
        state = [0]
        endpoints = [0]
        assert len(seq) == sum(ns)
        for n,x in zip(ns,A):
            sub,seq = seq[:n],seq[n:]
            assert sub.count('C')-sub.count('D') == x
            for letter in sub:
                state.append(state[-1]+dict(C=a,I=0,D=-b)[letter])
            endpoints.append(state[-1])
        assert state[-1] == 0
        recorded = dict(peak=max(state),trough=min(state),range=max(state)-min(state),
                        edges=max(endpoints)-min(endpoints))
        assert recorded[field] == int(row[field])


def nums(s):
    return tuple(map(int,s.split()))


with gzip.open('raw.csv.gz','rt') as f:
    obs = {}
    for row in csv.DictReader(f):
        key = nums(row['lengths']),nums(row['A']),int(row['a']),int(row['b'])
        assert key not in obs
        validate_witness(*key,row)
        obs[key] = row
disjoint = fractional = None
for a,b in pairs:
    tally=Counter()
    hidden=over=None
    for ns in design:
        for A in product(*(range(-n,n+1) for n in ns)):
            tally['profiles'] += 1
            pred = ticks(ns,A,a,b)
            row = obs.pop((ns,A,a,b),None)
            if (row is None) != (pred is None):
                tally['feasibility_errors'] += 1
                continue
            if pred is None:
                if a < b and (b*sum(A))%(b-a) and fractional is None:
                    if sum(max(0,x) for x in A)*(b-a) <= b*sum(A) <= sum((n+x)//2 for n,x in zip(ns,A))*(b-a):
                        fractional = ns,A,a,b
                continue
            tally['feasible'] += 1
            tally['traces'] += int(row['traces'])
            err = abs(pred-int(row['range']))
            tally['max_error'] = max(tally['max_error'],err)
            edge = int(row['edges'])
            independent = int(row['peak'])-int(row['trough'])
            assert edge <= pred <= independent
            h = (int(pred)-edge,ns,A,int(pred),edge)
            o = (independent-int(pred),ns,A,int(pred),independent)
            if hidden is None or h[0]>hidden[0]:
                hidden=h
            if over is None or o[0]>over[0]:
                over=o
            if a<b and o[0]>0 and not int(row['peak_mask']) & int(row['trough_mask']):
                tally['disjoint_over']+=1
                if disjoint is None:
                    disjoint=row
    print(a,b,dict(tally),'feasibility_errors',tally['feasibility_errors'])
    print('hidden',hidden,'over',over)
    assert not tally['max_error'] and not tally['feasibility_errors']
    assert hidden[0]>0 and over[0]>0
assert not obs
print('disjoint',disjoint)
print('fractional',fractional)
assert fractional is not None
assert disjoint is not None
