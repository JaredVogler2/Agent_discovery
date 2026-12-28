"""Assemble one record per eligible WALS ID. No names or coordinates kept."""
import csv,hashlib,subprocess,sys
from collections import Counter
from pathlib import Path

CACHE=Path('scratch')
CACHE.mkdir(exist_ok=True)
csv.field_size_limit(20000000)
log=[]
def rows(source,table):
    prefix={'wals':'cldf-datasets/wals/v2020.6','glottolog':'glottolog/glottolog-cldf/v5.2'}[source]
    url=f'https://raw.githubusercontent.com/{prefix}/cldf/{table}.csv'
    p=CACHE/(source+'-'+table+'.csv')
    if not p.exists():p.write_bytes(subprocess.check_output(['curl','-fsSL','--retry','3','--max-time','90',url]))
    log.append((url,hashlib.sha256(p.read_bytes()).hexdigest()))
    with p.open(encoding='utf-8-sig') as f:yield from csv.DictReader(f)

def unique(records):
    d={}
    for r in records:
        assert r['ID'] not in d
        d[r['ID']]=r
    return d

def save(file,head,data):
    with open(file+'.csv','w') as f:
        w=csv.writer(f,lineterminator='\n')
        w.writerow(head.split())
        w.writerows(data)

gl=unique(rows('glottolog','languages'))
category={r['Language_ID']:r['Value'] for r in rows('glottolog','values') if r['Parameter_ID']=='category'}
print('Glottolog categories',Counter(category.values()))
def root(code):
    if code not in gl:return '','unmatched'
    field=gl[code]
    if category[code] not in ('Spoken_L1_Language','Dialect'):return '','not_L1'
    family=field['Family_ID']
    if family and category.get(family)=='Family':return family,'family'
    lang=field['Language_ID'] or code
    if gl[lang]['Is_Isolate'].lower() in ('true','1','yes'):return lang,'isolate'
    return '','no_root'

wals=unique(rows('wals','languages'))
codes={r['ID']:r['Name'] for r in rows('wals','codes') if r['Parameter_ID']=='81A'}
seen=set()
stats=Counter()
out=[]
for v in rows('wals','values'):
    if v['Parameter_ID']!='81A':continue
    i=v['Language_ID']
    assert i not in seen
    seen.add(i)
    row=wals[i]
    if not all(row[k] for k in ('Family','Genus','Macroarea')):
        stats['missing']+=1
        continue
    if row['Family'].lower()=='other':
        stats['other']+=1
        continue
    code=row['Glottocode']
    group,status=root(code)
    stats[status]+=1
    order=codes[v['Code_ID']]
    out.append([i,row['Macroarea'],row['Family'],row['Genus'],code,group,status,order])
save('raw','id area family genus code root status order',sorted(out))
save('inputs','url sha256',log)
print('81A',len(seen),'retained',len(out),'coverage',stats)
