from fractions import Fraction as F
from functools import cache
from collections import Counter, defaultdict
import csv
from phase import parts, losses


def S(t):
    return (t**3-t)//6 if t > 0 else 0


@cache
def kernel(b, m):
    return b*b-1-F(8*S(b-m)-2*S(b-2*m), b)


def recover(n, curve):
    y = list(curve)
    c = {}
    for b in range(len(y), 2, -1):
        c[b] = (y[-1]-y[b-3])*F(b, 8)
        for i in range(len(y)):
            y[i] -= c[b]*kernel(b, i+1)
    c[2] = y[-1]/3
    c[1] = n-sum(b*v for b, v in c.items())
    return Counter(c)


def analyze():
    data = defaultdict(list)
    with open('raw.csv') as f:
        for bs, mode, m, loss in list(csv.reader(f))[1:]:
            key = tuple(map(int, bs.split())), mode
            assert int(m) == len(data[key])+1
            data[key].append(F(loss))
    errors = []
    ncases = 0
    for (bs, mode), y in data.items():
        if mode != 'white':
            continue
        errors.extend(abs(v-sum(kernel(b,m) for b in bs)) for m,v in enumerate(y,1))
        assert recover(sum(bs), y) == Counter(bs)
        ncases += 1
    print('histograms checked including repeats', ncases, 'scales', len(errors), 'max error', max(errors))
    assert not max(errors)
    for mode in ('ordinary','ma'):
        a,b = [v for (_,k),v in data.items() if k == mode]
        print(mode, 'first minus second', *[x-y for x,y in zip(a,b)])
    for bs in [(3,)+(1,)*6,(2,2)+(1,)*5]:
        print(bs, *data[bs,'white'])


def search():
    seen = {}
    weights = {b: (b-1,)+tuple(int(27720*kernel(b,m)) for m in (1,2,4,8,12))
               for b in range(2,13)}
    for mass in range(61):
        for bs in parts(mass, 12, 2):
            key = tuple(map(sum,zip(*(weights[b] for b in bs)))) if bs else (0,)*6
            if key in seen:
                print('collision at candidate', len(seen)+1)
                curves = []
                for x in [seen[key],bs]:
                    y = losses(x+(1,)*(60-sum(x)), 'white', 12)
                    assert y == [sum(kernel(b,m) for b in x) for m in range(1,13)]
                    print(x, 'missing',key[0], 'losses',*y)
                    curves.append(y)
                a,b = curves
                assert a != b and all(a[i]==b[i] for i in (0,1,3,7,11))
                return
            seen[key] = bs
    print('no collision', len(seen))


if __name__ == '__main__':
    analyze()
    search()
