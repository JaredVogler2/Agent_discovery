from collections import defaultdict
from study import energy


def boundary(n, m, gaps):
    change2 = 0
    for start in range(n-2*m+1):
        a = [0]*start + [-1]*m + [1]*m + [0]*(n-start-2*m)
        for i in gaps:
            change2 += 2*a[i]*(a[i-1]+a[i+1])-a[i]**2
            if i+2 in gaps:
                change2 += a[i]*a[i+2]
    return 32*m*(n-2*m+1)+8*change2


count = 0
for n in range(5, 15):
    for mask in range(0, 1 << (n-1), 2):
        if mask & mask << 1:
            continue
        gaps = {i for i in range(n) if mask >> i & 1}
        for m in range(1, n//2+1):
            assert energy(n, m, mask, 0, 0) == boundary(n, m, gaps)
            count += 1
print('ordinary window checks', count)

for n in range(18, 22):
    counts = defaultdict(set)
    for mask in range(1 << n):
        if mask & (mask << 1 | mask >> (n-1)):
            continue
        g = mask.bit_count()
        p = sum((mask >> i & 1)*(mask >> ((i+2) % n) & 1) for i in range(n))
        counts[g].add(p)
    for g in range(n//2+1):
        low, high = max(0, 3*g-n), max(0, g-int(2*g < n))
        assert counts[g] == set(range(low, high+1))
    for m in range(2, (n-1)//4+1):
        scores = defaultdict(list)
        for mask in range(1 << n):
            if mask & (mask << 1 | mask >> (n-1)):
                continue
            scores[mask.bit_count()].append(energy(n, m, mask, 0, 1))
        for g, values in scores.items():
            assert set(values) == {32*m*n+16*((3*m-6)*g+(m-3)*p)
                                   for p in counts[g]}
        print(n, m, sum(map(len, scores.values())), 'energies verified')
