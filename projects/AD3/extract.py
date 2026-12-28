"""Derive a binary panel from Witts et al. (2016), CC BY 4.0."""
import openpyxl,hashlib,sys,io,csv,re
from fractions import Fraction as F
from pathlib import Path
from urllib.request import urlopen

URL='https://pmc-oa-opendata.s3.amazonaws.com/PMC4894978.1/ncomms11738-s2.xlsx'
SHA='9b8d7d9334845b168aedebbb01cc600cf55d5eac472d274a969fc26d28a8273f'

def heights(v):
    if not re.fullmatch(r'\d+(?:\.\d+)?(?:-\d+(?:\.\d+)?)?',str(v)):return None
    pieces=list(map(F,str(v).split('-')))
    assert pieces[-1]>=pieces[0]
    return pieces[0],pieces[-1]

if __name__=='__main__':
    raw=Path(sys.argv[1]).read_bytes() if len(sys.argv)>1 else urlopen(URL,timeout=60).read()
    assert hashlib.sha256(raw).hexdigest()==SHA
    data=list(openpyxl.load_workbook(io.BytesIO(raw),read_only=True)['B - 2006'].values)
    idx=[*range(6,49),*range(52,66)]
    with open('taxa.csv','w') as f:
        w=csv.writer(f,lineterminator='\n')
        w.writerow(['row','label'])
        w.writerows((i,str(data[i-1][0]).strip()) for i in idx)
    with open('windows.csv','w') as f:
        w=csv.writer(f,lineterminator='\n')
        w.writerow(['column','lo','hi','block',*idx])
        for j in range(2,177):
            values=[data[i-1][j-1] for i in idx]
            assert all(type(v)==int and v>=0 for v in values)
            h=heights(data[0][j-1])
            if h is None:
                print('excluded header',j,data[0][j-1])
                continue
            l,u=h
            block='prior' if 500<=l and u<800 else 'test' if 800<=l and u<=1007 else 'outside'
            w.writerow([j,float(l),float(u),block,*[int(v>0) for v in values]])
