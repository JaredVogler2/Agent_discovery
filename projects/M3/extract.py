"""Read a specific IPAC line table, keeping near-infrared odd-J transitions."""
import csv, hashlib, sys
from pathlib import Path
from urllib.request import urlopen

REV='d36e6293b1f25de9304c5b3516dc6f7cac6add07'
URL=f'https://raw.githubusercontent.com/mpound/pdrtpy/{REV}/pdrtpy/tables/RoueffEtAl.tab'


def main(path):
    if not path.exists():
        with urlopen(URL,timeout=60) as src:
            path.write_bytes(src.read())
    raw=path.read_bytes()
    print(URL,hashlib.sha256(raw).hexdigest())
    head,*rows=raw.decode().splitlines()
    cols=[i for i,c in enumerate(head) if c=='|']
    def parse(row):
        return [row[i+1:j].strip() for i,j in zip(cols,cols[1:])]
    result=[]
    for row in rows[3:]:
        r=dict(zip(parse(head),parse(row)))
        vu,ju,vl,jl=(int(r[k]) for k in ['vu','Ju','vl','Jl'])
        if vu in (1,2,3) and vl==vu-1 and ju in (1,3,5,7,9) and abs(ju-jl) in (0,2):
            if 1.5<=float(r['lambda'])<=4.8 and float(r['A'])>0:
                result.append((vu,ju,vl,jl,r['lambda'],r['Tu'],r['gu'],r['A']))
    with open('lines.csv','w',newline='') as dst:
        out=csv.writer(dst)
        out.writerow('vu Ju vl Jl wavelength_um energy_K multiplicity A_s'.split())
        out.writerows(sorted(result))
    print('lines',len(result))


if __name__=='__main__':
    main(Path(sys.argv[1]))
