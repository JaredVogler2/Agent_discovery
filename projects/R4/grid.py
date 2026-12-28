from reservoir import *

modes=('full','ends','head','constant','uniform','no_tail')
rows=[]
for z in settings():
    row=dict(zip('V0 a b k C d'.split(),map(float,z)))
    for mode in modes:
        value,policy=reach(z,mode)
        audit(z,mode,policy)
        row[mode]=value
        row[mode+'_rates']=' '.join(map(str,policy))
        if mode in ('full','ends','head'):
            assert reach(z,mode,4)[0]==enumerate_rates(z,mode)
    assert row['constant']<=row['full']<=min(row[m] for m in ('ends','head','uniform','no_tail'))
    row['gap_lower']=row['ends']-row['head']-4
    row['gap_upper']=row['ends']+4-row['head']
    row['certified']=int(row['gap_lower']>=20)
    rows.append(row)
    v,a,b,k,C,d=z
    for control in [(v,a,b,k,C,F(int(d))),(v,a,a,k,C,d),(v,F(0),F(0),k,C,d)]:
        assert reach(control)==reach(control,'ends')
        audit(control,'full',(0,0,0,0))
assert len(rows)==192
with open('grid.csv','w') as f:
    out=csv.DictWriter(f,fieldnames=list(rows[0]),lineterminator='\n')
    out.writeheader()
    out.writerows(rows)
print('cases',len(rows),'certified',sum(r['certified'] for r in rows),'uncertain',sum(r['gap_lower']<20<=r['gap_upper'] for r in rows))
idx=max(range(len(rows)),key=lambda i:rows[i]['gap_lower'])
row=rows[idx]
z=list(settings())[idx]
print('case',idx+1,row)
with open('witness.csv','w') as f:
    out=csv.writer(f,lineterminator='\n')
    out.writerow('mode block time q storage margin head_only_margin'.split())
    for mode in ('ends','full'):
        value,policy=reach(z,mode)
        for rec in audit(z,mode,policy):out.writerow([mode,*rec])
