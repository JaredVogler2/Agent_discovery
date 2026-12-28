"""Usage: python3 blind.py PRIVATE_KEY.csv SEED. Keep the key private through prediction."""
import csv,random,sys
from decimal import Decimal as D
from itertools import product
FIELDS=[f't{t}_{j}' for t in range(6) for j in (1,2,3)]
def make(seed,key_path,challenge='challenge.csv'):
    assert 0<=int(seed)<2**64
    rng=random.Random(int(seed))
    with open('events1.csv') as f:rows=list(csv.DictReader(f))
    copies=[]
    for row in rows:
        for channel in (rng.randint(1,3),0):
            data=[]
            for t,j in product(range(6),(1,2,3)):
                x=D(row[f't{t}_{j}'])
                if t>=3:x-=D('0.10') if channel==0 else D('0.30')*(channel==j)
                value=f'{x:.8f}'
                assert D(value)==x
                data.append(value)
            copies.append(([row['pair'],row['kind'],channel],data))
    rng.shuffle(copies)
    with open(challenge,'w') as f,open(key_path,'w') as g:
        w,k=(csv.writer(file,lineterminator='\n') for file in (f,g))
        w.writerow(['id',*FIELDS])
        k.writerow(['id','pair','kind','channel'])
        for i,(key,row) in enumerate(copies):
            w.writerow([i,*row])
            k.writerow([i,*key])

if __name__=='__main__':make(sys.argv[2],sys.argv[1])
