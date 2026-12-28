"""Balanced calendar sensitivity. Run after study.py with assertions enabled."""
from study import HERE, solve, slope, csv, Q, defaultdict


def main():
    data = defaultdict(list)
    with (HERE/'inputs/years.csv').open() as f:
        for row in csv.DictReader(f):
            if row['categories']:
                full = ''.join('W' if t=='2' else 'D' for t in row['categories'])
                data[row['station']].append((int(row['year']),full,full.count('W')))
    with (HERE/'trends.csv').open() as f:
        original = {(r['station'],r['design']):(Q(r['fixed_min']),Q(r['fixed_max']))
                    for r in csv.DictReader(f)}
    with (HERE/'phases.csv').open('w',newline='') as f:
        out = csv.writer(f, lineterminator='\n')
        out.writerow(['station','stride','origin','low','high'])
        for station,years in sorted(data.items()):
            dates = [y for y,_,_ in years]
            for stride in (1,36):
                widths = []
                signs = []
                for p in range(365):
                    mask = [(p+j*stride)%365 for j in range(10)]
                    annual = []
                    for _,full,wet in years:
                        line = list(full)
                        for i in mask:
                            line[i] = '?'
                        s = ''.join(line)
                        annual.append(solve(s,wet-s.count('W'))[:2])
                    low,high = slope(dates,annual)
                    if (stride,p) in [(1,177),(36,17)]:
                        design = 'cluster' if stride==1 else 'primary'
                        assert (low,high) == original[station,design]
                    out.writerow([station,stride,p,low,high])
                    widths.append(high-low)
                    signs.append(low<0<high)
                for n in ([365,356] if stride==1 else [365]):
                    print(station,stride,n,sum(signs[:n]),round(float(sum(widths[:n])/n),3),flush=True)


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError('Enable assertions')
    main()
