"""Registered flood-season panel, paired conditional sensitivity and exact witnesses."""
from solver import Box,solve
from pair import csv,SITES,Q,datetime,defaultdict,write
from synthetic import pattern

UNITS=864 # hundredths of a foot per second -> feet per day
SETS={'main':(5,2),'exact':(0,0),'wide':(10,5),'quality':(5,2)}


def panel(rows,scenario):
    qerr,herr=SETS[scenario]
    boxes=[]
    meta=[]
    for row in rows:
        if scenario=='quality' and row['quality'] not in ['Good','Excellent']:continue
        q,h=Q(row['flow']),Q(row['stage'])*100
        t=datetime.fromisoformat(row['time'])
        assert h.denominator==1
        boxes.append(Box(int(t.timestamp()),q*(100-qerr)/100,q*(100+qerr)/100,int(h)-herr,int(h)+herr))
        meta.append(row)
    return boxes,meta


def status(x,m):
    if len(x)<4:return 'short',0
    if len({r['datum'] for r in m})>1:return 'datum',0
    q=[p.a+p.b for p in x]
    k=q.index(max(q))
    if q[k]*10<11*max(q[0],q[-1]):return 'no_crest',0
    loop=any(max(a.a,b.a)<=min(a.b,b.b) for a in x[:k] for b in x[k+1:])
    return 'eligible',int(loop)


def main():
    base=defaultdict(list)
    for row in csv.DictReader(open('observations.csv')):
        t=datetime.fromisoformat(row['time'])
        if 3<=t.month<=8:base[row['site'],t.year].append(row)
    results=[]
    visits=[]
    selected=[]
    for site in sorted(SITES):
        print('site',site,flush=True)
        for year in range(2000,2025):
            group='primary' if year in [2011,2019] else 'preceding' if year in [2010,2018] else 'other'
            for sc in SETS:
                x,m=panel(base[site,year],sc)
                tag,loop=status(x,m)
                key=[site,year,group,sc,len(x),tag,loop]
                if tag!='eligible':
                    results.append(key+['']*9)
                    continue
                F,C,R,pair,cc,rc,certs,ci,ri=solve(x)
                rates=[a*UNITS for a in (F,C,R)]
                results.append(key+rates+[C>F,F*UNITS>Q(1,100),' '.join(map(str,pair)) if F else '',pattern(cc),pattern(rc),f'{ci} {ri}'])
                if group=='primary' and sc=='main':selected.append((site,year,x,m,F,C-F))
                for i,p in enumerate(x):
                    line=[site,year,sc,i,m[i]['time'],p.a,p.b,p.L,p.U]
                    for tag in ['free','common','mixed']:
                        line.extend(v[i] for v in certs[tag])
                    visits.append(line)
    write('windows.csv','site year group scenario n status loop F C R separation above pair cycle_C cycle_R iterations',results)
    write('witnesses.csv','site year scenario index time a b L U free_q free_h free_z common_q common_h common_z mixed_q mixed_h mixed_z',visits)
    print('eligible primary',len(selected))
    omitted=[]
    for reason,col in [('F',4),('gap',5)]:
        if not selected:continue
        s,y,x,m,*_=max(selected,key=lambda z:z[col])
        print('omission target',reason,s,y,len(x),flush=True)
        for i,r in enumerate(m):
            a=x[:i]+x[i+1:]
            b=m[:i]+m[i+1:]
            F,C,R=solve(a,verify=False)[:3]
            omitted.append([reason,s,y,i,r['time'],status(a,b)[0],F*UNITS,C*UNITS,R*UNITS])
    write('omit.csv','reason site year index time status F C R',omitted)
    for sc in SETS:
        for group in ['primary','preceding','other']:
            data=[r for r in results if r[2]==group and r[3]==sc and r[5]=='eligible']
            print(sc,group,'eligible loop Fpositive separation >0.01 maxF maxGap',
                  len(data),sum(r[6] for r in data),sum(r[7]>0 for r in data),sum(r[10] for r in data),
                  sum(r[11] for r in data),float(max((r[7] for r in data),default=0)),
                  float(max((r[8]-r[7] for r in data),default=0)))

if __name__=='__main__':main()
