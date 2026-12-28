"""Whole-period signatures with exact weights and no reversal quotient."""
from collections import Counter,defaultdict
from itertools import product
from functools import lru_cache
import csv

def load():
    with open('inputs.csv') as f:
        reader=csv.reader(f)
        next(reader)
        for p,q,tag,r,c,bits in reader:
            rows=tuple(bits[i:i+4] for i in range(0,len(bits),4))
            yield int(p),int(q),tag,r,c,rows

def families(r,c,rows):
    yield 'row',r,c,rows
    cols=tuple(''.join('1' if v=='0' else '0' for v in col) for col in zip(*rows))
    yield 'column',c,r,cols

@lru_cache(None)
def cycle(word,marks):
    code=''.join(str(2*int(u)+int(v)) for u,v in zip(word,marks))
    return min(code[i:]+code[:i] for i in range(len(code)))

def signature(p,q,r,c,rows):
    z=Counter()
    for direction,own,cross,words in families(r,c,rows):
        for w,flag in zip(words,own):
            z[direction,cycle(w,cross)]+=p if flag=='1' else q
    return tuple(sorted(z.items()))

def broad(r,rows):
    return any(flag=='1' and w[0]!=w[1] for flag,w in zip(r,rows))

def census():
    with open('size.csv','w') as out:
        wr=csv.writer(out,lineterminator='\n')
        wr.writerow(['m','p','q','balanced_cells','layouts','groups','mixed_groups','mixed_layouts'])
        for m in (2,4,6):
            choices=[''.join(u) for u in product('01',repeat=4) if u.count('1')==2]
            cells=[u for u in product(choices,repeat=m) if all(v.count('1')==m//2 for v in zip(*u))]
            for p,q in [(2,1),(3,2)]:
                count=both=layouts=0
                for flags in product('01',repeat=m):
                    r=''.join(flags)
                    groups=defaultdict(int)
                    for rows in cells:
                        groups[signature(p,q,r,'1100',rows)]|=1<<broad(r,rows)
                    count+=len(groups)
                    z=sum(v==3 for v in groups.values())
                    both+=z
                    layouts+=int(z>0)
                wr.writerow([m,p,q,len(cells),2**m,count,both,layouts])
                assert bool(both)==(m==6 and p==2)

if __name__=='__main__':
    seen={}
    with open('signatures.csv','w') as out:
        wr=csv.writer(out,lineterminator='\n')
        wr.writerow(['p','q','family','cycle','weight_numerator'])
        for p,q,tag,r,c,rows in load():
            assert len(rows)==2*(p+q)
            assert all(w.count('1')==2 for w in rows)
            assert all(w.count('1')==p+q for w in zip(*rows))
            assert broad(r,rows)==(tag=='A')
            sig=signature(p,q,r,c,rows)
            if tag=='A':
                seen[p,q]=sig
                for (d,key),n in sig:
                    wr.writerow([p,q,d,key,n])
            else:
                assert seen.pop((p,q))==sig
    assert not seen
    census()
