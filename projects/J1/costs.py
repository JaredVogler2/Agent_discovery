"""Exact minimum left reassignments relative to all-up binning."""
import csv
from itertools import product
from study import HERE, mode, save, support


def costs(f,b):
    # base[i] already includes all events arriving from boundary i-1.
    base = [x+y for x,y in zip(f,[0]+b)]
    ans = {}
    for j in range(len(f)):
        for q in range(1+(b[j] if j<len(b) else 0)):
            target = base[j]+q
            if not target:
                continue
            move = [0]*len(b)
            carry = 0
            for i in reversed(range(len(f))):
                if i==j:
                    assert carry==q
                    carry = 0
                    continue
                required = max(0,base[i]+carry-target+int(i<j))
                allowed = b[i-1] if i>0 else 0
                if required>allowed or (i==j+1 and required>q):
                    break
                carry = q if i==j+1 else required
                if i:
                    move[i-1] = carry
            else:
                final = [x+y-z for x,y,z in zip(base,move+[0],[0]+move)]
                assert mode(final)==j and sum(final)==sum(base)
                if j not in ans or sum(move)<ans[j][0]:
                    ans[j] = sum(move),move
    assert sorted(ans)==support(f,b)
    return ans


def exhaustive():
    count = 0
    for seq in product(range(3),repeat=9):
        if not any(seq):
            continue
        f,b = list(seq[:5]),list(seq[5:])
        truth = {}
        for left in product(*(range(x+1) for x in b)):
            counts = f.copy()
            for j,n in enumerate(left):
                counts[j] += n
                counts[j+1] += b[j]-n
            win = mode(counts)
            truth[win] = min(truth.get(win,sum(b)),sum(left))
        assert {i:c for i,(c,m) in costs(f,b).items()} == truth
        count += 1
    print(count,'cost profiles checked')


def catalog():
    modes = {}
    denominators = {}
    with (HERE/'histograms.csv').open() as stream:
        for row in csv.DictReader(stream):
            if not int(row['n']):
                continue
            key = row['sequence'],row['subset'],int(row['week'])
            denominators[key] = int(row['ambiguous'])
            fixed,edges = {},{}
            for token in row['stored_histogram'].split():
                code,n = map(int,token.split('='))
                # Bin lower bound includes its exact lower tie for all-up.
                bin_index = (code+5)//10
                if code==10*bin_index-5:
                    edges[bin_index-1] = n
                else:
                    fixed[bin_index] = fixed.get(bin_index,0)+n
            start = min(set(fixed)|set(edges))
            stop = max(set(fixed)|{i+1 for i in edges})
            f = [fixed.get(i,0) for i in range(start,stop+1)]
            b = [edges.get(i,0) for i in range(start,stop)]
            result = costs(f,b)
            assert [i+start for i in result]==list(map(int,row['support'].split()))
            modes[key] = {i+start:(n,' '.join(f'{start+j}={l}' for j,l in enumerate(m) if l))
                          for i,(n,m) in result.items()}
    outputs = [['sequence','subset','difference','cost','early_mode','late_mode',
                'early_left','late_left','ambiguous','all_records']]
    with (HERE/'differences.csv').open() as stream:
        for row in csv.DictReader(stream):
            if not int(row['eligible']):
                continue
            key = row['sequence'],row['subset']
            a,b = [modes[key+(i,)] for i in (1,2)]
            total = int(row['early'])+int(row['late'])
            ambiguous = sum(denominators[key+(i,)] for i in (1,2))
            best = {}
            for x,y in product(a,b):
                candidate = (a[x][0]+b[y][0],x,y,a[x][1],b[y][1])
                if x-y not in best or candidate<best[x-y]:
                    best[x-y]=candidate
            assert sorted(best)==list(map(int,row['support'].split()))
            assert best[int(row['stored_right'])][0]==0
            for diff in sorted(best):
                outputs.append([*key,diff,*best[diff],ambiguous,total])
            low,high = [min(((v[0],d) for d,v in best.items() if d*sign>0),default=None)
                        for sign in (-1,1)]
            print(key,'base',row['stored_right'],'negative',low,'positive',high,
                  'boundary and total',ambiguous,total)
    save('costs.csv',outputs)


if __name__=='__main__':
    if not __debug__:
        raise RuntimeError('Enable assertions')
    exhaustive()
    catalog()
