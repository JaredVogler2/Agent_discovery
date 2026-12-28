"""Scenarios on Terrarium heights in integer units of 1/256 m."""
import csv,struct,zlib,hashlib
from collections import Counter
from itertools import product
from pathlib import Path
from reach import grid,certify,tighten,propagate,walk

def inputs():
    table=list(csv.DictReader(open('tiles.csv')))
    assert len(table)==4
    for tile in table:
        key=tile['key']
        raw=zlib.decompress(Path(key+'.z').read_bytes())
        assert hashlib.sha256(raw).hexdigest()==tile['height_sha256']
        data=struct.unpack('<65536i',raw)
        for i,j in product(range(8),repeat=2):
            block=[data[(32*i+r)*256+32*j+c] for r,c in product(range(32),repeat=2)]
            yield key,i,j,block

def main():
    src=[16*32+16]
    blocks=list(inputs())
    with open('blocks.csv','w') as f:
        w=csv.writer(f,lineterminator='\n')
        w.writerow('tolerance cap drop tile row col feasible independent exact recorded'.split())
        for tol,cap,d in product([3,10],[3,10,30],[0,1]):
            totals=Counter()
            g=grid(32,32,lambda i,j:(256*cap,256*d))
            for key,i,j,z in blocks:
                lo=[h-256*tol for h in z]
                hi=[h+256*tol for h in z]
                tight=tighten(g,lo,hi)
                common=[tol,cap,d,key,i,j]
                if tight is None:
                    totals['infeasible']+=1
                    w.writerow(common+[0,'','',''])
                    continue
                best,h=certify(g,*tight,src)
                independent=propagate(g,lo,hi,src)
                a={i for i,x in enumerate(independent) if x is not None}
                b={i for i,x in enumerate(best) if x is not None}
                assert b<=a
                recorded=''
                if all(abs(z[x]-z[y])<=c for x,links in enumerate(g) for y,c,_ in links):
                    ref=walk(g,z,src)
                    assert ref<=b
                    recorded=len(ref)
                    totals['recorded_valid']+=1
                    totals['recorded']+=recorded
                    totals['exact_on_recorded_valid']+=len(b)
                totals.update(valid=1,over=int(a!=b),independent=len(a),exact=len(b))
                w.writerow(common+[1,len(a),len(b),recorded])
            print(tol,cap,d,dict(totals),flush=True)
if __name__=='__main__':main()
