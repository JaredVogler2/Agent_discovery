"""Post-protocol strictness diagnostic and Figure 1 from the enumerated counts."""
import csv
import gzip
from itertools import groupby
from pathlib import Path

HERE = Path(__file__).resolve().parent


def key(row):
    return row['graph'], int(row['G']), tuple(map(int, row['r'].split()))


def main():
    negative = zero = 0
    example = {}
    with gzip.open(HERE/'raw.csv.gz', 'rt') as data:
        for (name, g, r), rows in groupby(csv.DictReader(data), key=key):
            if name == 'triangle' or len(r) < 3 or not min(r):
                continue
            triple = [(*map(int, row['c'].split()[:2]), int(row['count'])) for row in rows]
            total = sum(w for _, _, w in triple)
            first = sum(a*w for a, _, w in triple)
            second = sum(b*w for _, b, w in triple)
            joint = sum(a*b*w for a, b, w in triple)
            value = total*joint - first*second
            if value > 0 or (value < 0) != (max(r) < g < sum(r)):
                raise ValueError(name, g, r, value)
            negative += value < 0
            zero += value == 0
            if r == (1,)*4 and name == 'path':
                example[g] = value/total**2
    print('Post hoc strictness check', negative, 'negative and', zero, 'zero')
    svg = ['<svg xmlns="http://www.w3.org/2000/svg" width="560" height="250" viewBox="0 0 560 250">',
           '<rect width="560" height="250" fill="white"/>',
           '<g fill="#17374b" font-family="sans-serif" text-anchor="middle">',
           '<text x="280" y="30" font-size="17">Covariance of two overlaps for four singleton surveys</text>',
           '<path d="M46 62H514" stroke="#17374b"/>']
    for g, cov in sorted(example.items()):
        x, height = 110*(g-1)+115, -2500*cov
        svg.append(f'<rect fill="#087b77" x="{x-32}" y="62" width="64" height="{height:.3f}"/>')
        svg.append(f'<text x="{x}" y="{83+height:.3f}" font-size="14">{cov:.4f}</text>')
        svg.append(f'<text x="{x}" y="213" font-size="14">{g}</text>')
    svg.append('<text x="280" y="239" font-size="15">Pooled richness G</text></g></svg>')
    (HERE/'covariance.svg').write_text('\n'.join(svg) + '\n')


if __name__ == '__main__':
    main()
