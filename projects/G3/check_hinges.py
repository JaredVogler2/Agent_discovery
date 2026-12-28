"""Independent lead check of attainable triples, without using a run formula."""
from collections import Counter, defaultdict
import csv
from itertools import product


def terms(block):
    k = block.count("1")
    return tuple(max(k-j, 0) for j in (1,2,3))


def add(a, b):
    return tuple(x+y for x,y in zip(a,b))


def observe(word):
    padded = word + word[:3]
    acc = (0,0,0)
    for i in range(len(word)):
        acc = add(acc, terms(padded[i:i+4]))
    return (len(word),word.count("1"),(word+word[0]).count("01")), acc


possible = defaultdict(Counter)
for init in map(''.join, product('01',repeat=3)):
    state = {(init,init.count('1'),init.count('01'),(0,0,0)):1}
    for n in range(4,21):
        nxt = Counter()
        for (tail,m,r,t),num in state.items():
            for ch in '01':
                u = tail+ch
                nxt[u[1:],m+int(ch),r+int(u.endswith('01')),add(t,terms(u))] += num
        state = nxt
        if n>=18:
            for (tail,m,r,t),num in state.items():
                join = tail+init
                for i in range(3):
                    t = add(t,terms(join[i:i+4]))
                possible[n,m,r+int(tail[-1]+init[0]=='01')][t] += num
count = 0
with open('hinges.csv') as f:
    for row in list(csv.reader(f))[1:]:
        key = tuple(map(int,row[:3]))
        choices = possible.pop(key)
        assert sum(choices.values())==int(row[3])
        for a,fn,w in [(4,min,row[-2]),(7,max,row[-1])]:
            target = tuple(map(int,row[a:a+3]))
            assert target == tuple(map(fn,zip(*choices))) and target in choices
            assert observe(w)==(key,target)
        count += 1
assert not possible
print(count, 'classes verified by independent triple enumeration')
