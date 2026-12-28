"""Independent trace evidence. No analytical capacities used."""
from itertools import product, accumulate
import csv
from gzip import GzipFile
from io import TextIOWrapper

design = [(3,)*k for k in range(1,5)] + [(4,)*k for k in range(1,4)] + [(2,3,4,3)]
pairs = [(1,1),(2,3),(4,5),(3,5)]


def evidence(ns, a, b):
    boundaries = list(accumulate(ns, initial=0))
    positions = [sum(1<<k for k in range(len(ns))
                     if boundaries[k] <= t <= boundaries[k+1]) for t in range(sum(ns)+1)]
    positions[0] = positions[-1] = positions[0] | positions[-1]
    table = {}
    change = {1:a, -1:-b, 0:0}
    for trace in product((-1,0,1), repeat=sum(ns)):
        if trace.count(1)*a != trace.count(-1)*b:
            continue
        profile = tuple(sum(trace[i:j]) for i,j in zip(boundaries,boundaries[1:]))
        state = list(accumulate(map(change.__getitem__, trace), initial=0))
        hi, lo = max(state), min(state)
        edge = [state[i] for i in boundaries]
        row = table.setdefault(profile, [0,-1,-1,-1,1,0,0,'','','',''])
        row[0] += 1
        if hi-lo > row[1]:
            row[1], row[7] = hi-lo, trace
        if max(edge)-min(edge) > row[2]:
            row[2], row[8] = max(edge)-min(edge), trace
        if hi > row[3]:
            row[3], row[9], row[5] = hi, trace, 0
        if lo < row[4]:
            row[4], row[10], row[6] = lo, trace, 0
        if hi == row[3] or lo == row[4]:
            for k,s in enumerate(state):
                if s == row[3]:
                    row[5] |= positions[k]
                if s == row[4]:
                    row[6] |= positions[k]
    for A, row in sorted(table.items()):
        names = [''.join('ICD'[v] for v in t) for t in row[7:]]
        yield (' '.join(map(str,ns)),a,b,' '.join(map(str,A)),*row[:7],*names)


if __name__ == '__main__':
    with GzipFile('raw.csv.gz','wb',mtime=0) as compressed:
        with TextIOWrapper(compressed,encoding='ascii',newline='') as f:
            w = csv.writer(f,lineterminator='\n')
            w.writerow('lengths a b A traces range edges peak trough peak_mask trough_mask range_trace edges_trace peak_trace trough_trace'.split())
            for ns in design:
                for a,b in pairs:
                    w.writerows(evidence(ns,a,b))
