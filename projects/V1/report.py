import csv,sys
from collections import Counter

def unrelated(offset):return offset not in ('0','1','tie')
def cls(offset):return 'other' if unrelated(offset) else offset
def summarize(rows):
    false=[r for r in rows if unrelated(r['ungapped'])]
    for label,univ in [('all',rows),('false',false),('tree',[r for r in false if r['tree_stable']=='1']),
                       ('site',[r for r in false if r['site_stable']=='1']),
                       ('both',[r for r in false if r['tree_stable']==r['site_stable']=='1'])]:
        print(label,len(univ),len({r['tree'] for r in univ}),len({r['q'] for r in univ}),
              'gap',Counter(cls(r['gap']) for r in univ),'position',sum(int(r['position']) for r in univ))
def main(part):
    with open(f'controls{part}.csv') as f:ctrl=list(csv.DictReader(f))
    with open(f'cases{part}.csv') as f:cases=list(csv.DictReader(f))
    table=[]
    for frame in sorted(set(r['frame'] for r in ctrl)):
        print('FRAME',frame)
        controls=[r for r in ctrl if r['frame']==frame]
        sub=[r for r in controls if r['eligible']=='1']
        print('controls',len(controls),len(sub))
        for name in ('full','short','gap'):
            print(name,Counter(cls(r[name]) for r in controls),Counter(cls(r[name]) for r in sub))
        rows=[r for r in cases if r['frame']==frame]
        assert len(rows)==29*len(sub)
        print('ungapped',Counter(cls(r['ungapped']) for r in rows))
        summarize(rows)
        print('central')
        summarize([r for r in rows if 10<=int(r['q'])<=20])
        for key,count in sorted(Counter((cls(r['ungapped']),r['tree_stable'],r['site_stable'],cls(r['gap'])) for r in rows).items()):
            table.append([frame,*key,count])
        ranked=sorted((r for r in rows if unrelated(r['ungapped'])),key=lambda r:(-int(r['radius']),r['tree'],int(r['q'])))
        if ranked:print('best',ranked[0])
    with open(f'confusion{part}.csv','w') as f:
        csv.writer(f,lineterminator='\n').writerows([['frame','winner','tree','site','gap','count']]+table)
if __name__=='__main__':main(sys.argv[1])
