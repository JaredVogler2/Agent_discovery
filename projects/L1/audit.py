"""Registered weekly summaries and post hoc comparator replacing fractions by counts."""
import csv
from collections import Counter
from study import HOME,WEEKS,candidates,write,LAGS

def rows(name):
    with (HOME/name).open() as fp:
        return list(csv.DictReader(fp))

def count_vote(observations):
    degree,counts,zeros = Counter(),Counter(),Counter()
    for a,b,h in observations:
        degree.update([a,b])
        if h:
            counts[a,h]+=1
            counts[b,-h]+=1
        else:
            zeros.update([a,b])
    eligible = sorted(((v,x,s) for (x,s),v in counts.items() if 2*v>degree[x]),reverse=True)
    if not eligible:
        return ('null',0)
    if len(eligible)>1 and eligible[0][0]==eligible[1][0]:
        return None
    return eligible[0][1:]

def substitutions(observations):
    yield observations
    for j,(a,b,h) in enumerate(observations):
        for t in LAGS:
            if t!=h:
                yield observations[:j]+[(a,b,t)]+observations[j+1:]

trials = rows('trials.csv')
labels = {(r['week'],r['kind'],r['a'],r['b'],int(r['sa']),int(r['sb'])):r['lag']
          for r in rows('labels.csv')}
edges = [(r['a'],r['b']) for r in rows('training.csv') if r['fixed']=='1']
out = []
for kind in ('raw','coarse'):
    results = []
    for w in WEEKS[2:]:
        part = [r for r in trials if r['kind']==kind and r['week']==w]
        for r in part:
            x,s = r['node'],int(r['shift'])
            observations = []
            for a,b in edges:
                h = labels[w,kind,a,b,s*(x==a),s*(x==b)]
                if h:
                    observations.append((a,b,int(h)))
            r['C'] = int(count_vote(observations)==(x,s))
            r['C1'] = int(all(count_vote(y)==(x,s) for y in substitutions(observations)))
        for null in (False,True):
            selected = [r for r in part if (r['node']=='null')==null]
            counts = [sum(int(r[k]) for r in selected)
                      for k in 'J L J1 L1 C C1 incident visible correct'.split()]
            gains = sum(r['J1']>r['L1'] for r in selected)
            losses = sum(r['J1']<r['L1'] for r in selected)
            out.append([kind,w,int(null),len(selected),*counts,gains,losses])
            if not null:
                results.append(counts)
    for k,col in zip(('J','L','J1','L1','C','C1','difference'),
                     zip(*(r[:6]+[r[2]-r[3]] for r in results))):
        print(kind,k,sum(col),'leave one out',sum(col)-max(col),sum(col)-min(col))
write('weekly.csv','kind week null n J L J1 L1 C C1 incident visible correct J1_only L1_only',out)
