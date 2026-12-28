"""Post hoc exact check of the moving-average formula, including lag three."""
from fractions import Fraction
from study import energy


def check():
    count = 0
    for n in (17, 24):
        for m in range(2, (n - 1) // 4 + 1):
            h = [-1] * m + [1] * m
            r = [sum(x*y for x, y in zip(h, h[k:])) for k in range(4)]
            for a2 in (-1, 1):
                v = Fraction(a2, 2)
                u = 1 + v*v
                baseline = u*r[0] + 2*v*r[1]
                complete = energy(n, m, 0, a2, 1)
                for j in range(2, n - 1):
                    mask = 1 + (1 << j)
                    distance = min(j, n-j)
                    delta = 2*((3*m-6)*u - 4*m*v)
                    if distance == 2:
                        delta += 2*(u/4-v)*r[2]
                    if distance == 3:
                        delta += v*r[3]/2
                    ratio = 1 + delta/(n*baseline)
                    if ratio != Fraction(energy(n, m, mask, a2, 1), complete):
                        raise ArithmeticError((n, m, a2, j))
                    count += 1
    return count


if __name__ == '__main__':
    print('Exact circular MA(1) two-gap cases passed:', check())
