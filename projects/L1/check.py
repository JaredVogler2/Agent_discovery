"""Exhaustive verification by multi-source BFS to the nearest decoding failure."""
from itertools import combinations,product
from collections import deque
from study import LAGS,candidates,vector,dist

graphs = words = checked = 0
for n in (2,3,4):
    nodes = range(n)
    potential = list(combinations(nodes,2))
    for mask in product((0,1),repeat=len(potential)):
        graphs += 1
        edges = [e for e,m in zip(potential,mask) if m]
        deg = [sum(i in e for e in edges) for i in nodes]
        code = [vector(edges,c) for c in candidates(nodes)]
        assert min(dist(a,b) for a,b in combinations(code,2)) == min(
            deg+[deg[a]+deg[b]-2 for a,b in edges])
        costs = {y:[dist(y,c) for c in code] for y in product(LAGS,repeat=len(edges))}
        words += len(costs)
        for i in range(len(code)):
            failures = {y:0 for y,c in costs.items() if c[i]>min(c) or c.count(c[i])>1}
            queue = deque(failures)
            while queue:
                y = queue.popleft()
                for j in range(len(y)):
                    for b in LAGS:
                        z = y[:j]+(b,)+y[j+1:]
                        if z not in failures:
                            queue.append(z)
                            failures[z] = failures[y]+1
            for y,c in costs.items():
                gap = min(c[:i]+c[i+1:])-c[i]
                assert failures[y]==max(0,(gap+1)//2)
                checked += 1
print(graphs,'graphs,',words,'graph-word pairs,',checked,'candidate distances checked')
