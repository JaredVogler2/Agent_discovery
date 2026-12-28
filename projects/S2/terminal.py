"""Height ordering and endpoint signs on the previously selected EFN pairs."""
import csv,sys
from collections import Counter
from earth import box,scalar,free_corners
from pair import eligible,stage

def rows(path):
    with open(path) as f:
        data=list(csv.DictReader(f))
    assert len(data)==824 and len({r['Code'] for r in data})==824
    return {r['Code']:r for r in data}

def where(row,height,angle):
    begin=box(float(row['H-beg']),.005)
    end=box(float(row['H-end']),.005)
    peak=box(float(row['H-max']),.05)
    if not row['ZenDis'] or float(row['ZenDis'])>=angle or begin[0]<=end[1]:
        return 'outside'
    if any(t[0]>begin[1]+1e-8 or t[1]<end[0]-1e-8 for t in (peak,height)):
        return 'outside'
    if peak[1]<height[0]-1e-8:
        return 'below'
    if peak[0]>height[1]+1e-8:
        return 'above'
    return 'overlap'

source,final=map(rows,sys.argv[1:3])
assert set(source)==set(final)
out=[]
for code,first in source.items():
    if not eligible(first):
        continue
    r={**first,**final[code]}
    if not all(r[k] and float(r[k])>0 for k in ['Hvter','Vter','H-end']):
        continue
    height=box(float(r['Hvter']),.05)
    terminal=[]
    for width in (.05,.55):
        v=box(float(r['Vter']),width)
        result=scalar(v,(-90.,90.),height)
        free_corners(v,(-90.,90.),height,result)
        terminal.append(result['sign'])
    initial,peak=[stage(r,start,1,0,True)['sign'] for start in (True,False)]
    out.append(dict(code=code,initial=initial,peak=peak,end=terminal[0],stress=terminal[1],
                    loc85=where(r,height,85),loc75=where(r,height,75)))
print('eligible',len(out))
for key in ('loc85','loc75'):
    print(key,sorted(Counter(r[key] for r in out).items()))
for key in ('end','stress'):
    print('initial,peak,'+key,sorted(Counter(r['initial']+r['peak']+r[key] for r in out).items()))
    print('strictly negative',sum(r[key]=='-' for r in out))
for r in out:
    if r['peak']=='-' and r['initial']=='+':
        print(r)
