"""Separate primary-season review using LP on increments."""
from itertools import permutations
from fractions import Fraction as F
from datetime import datetime,timezone
from collections import defaultdict,Counter
from pathlib import Path
import csv,gzip
from scipy.optimize import linprog
import numpy as np

def rows(name):
    with gzip.open(Path(__file__).with_name(name+'.csv.gz'),'rt') as f:
        for r in csv.DictReader(f):
            t=datetime.fromisoformat(r['time']).astimezone(timezone.utc)
            yield (r['monitoring_location_id'][5:],r['field_visit_id']),t,r

def field(retained=None):
    readings=defaultdict(lambda:defaultdict(list))
    channels=defaultdict(list)
    for visit,t,r in rows('channel'):
        channels[visit].append((t,r))
    for visit,t,r in rows('field'):
        assert r['vertical_datum']=='None'
        if r['reading_type'] in ('MeanGageHeight','Discharge'):
            readings[(visit,t)][r['reading_type']].append(r)
    audit=Counter()
    usable=defaultdict(list)
    for (visit,t),group in readings.items():
        if not (2000<=t.year<=2024):continue
        if len(group['Discharge'])!=1 or len(group['MeanGageHeight'])!=1:
            audit['unpaired']+=1
            continue
        q,h=group['Discharge'][0],group['MeanGageHeight'][0]
        assert q['unit_of_measure']=='ft^3/s' and h['unit_of_measure']=='ft'
        assert q['parameter_code']=='00060' and h['parameter_code']=='00065'
        if any(z['approval_status']!='Approved' or z['qualifier'] for z in (q,h)):
            audit['flag']+=1
            continue
        ch=[r for when,r in channels[visit] if when==t or len(channels[visit])==1]
        if not ch or len({r['measurement_number'] for r in ch})!=1:
            audit['channel key']+=1
            continue
        if any(r['channel_measurement_type'] not in {'adcp','point_velocity'} for r in ch):
            audit['method']+=1
            continue
        if len(set(r['channel_measurement_type'] for r in ch))>1:
            audit['mixed']+=1
            continue
        try:
            Q,H=F(q['value']),F(h['value'])
            flows=[F(r['channel_flow']) for r in ch]
        except ValueError:
            audit['numeric']+=1
            continue
        if min([Q]+flows)<=0 or abs(sum(flows)-Q)*100>Q:
            audit['flow']+=1
            continue
        usable[visit[0],t].append((Q,H,q['measurement_rated']))
    water=defaultdict(list)
    for (site,t),group in usable.items():
        if len(group)!=1:
            audit['duplicates']+=len(group)
            continue
        audit['accepted']+=1
        if retained is not None:
            retained[site,t]=group[0]
        if t.year in [2011,2019] and 3<=t.month<=8:
            water[site,t.year].append((int(t.timestamp()),*group[0]))
    print(audit)
    return water

def rates(panel,dq,dh):
    n=len(panel)
    seconds=[r[0] for r in panel]
    days=np.diff(seconds)/86400
    mat=[]
    rhs=[]
    arcs=[]
    Fmin=F(0)
    for i,j in permutations(range(n),2):
        if panel[i][1]*(100+dq)>panel[j][1]*(100-dq):continue
        diff=panel[i][2]-panel[j][2]-F(dh,50)
        arcs.append((i,j,-diff))
        Fmin=max(Fmin,diff*86400/abs(seconds[i]-seconds[j]))
        # z_j-z_i <= -diff. Variables are consecutive changes and rate.
        a=np.zeros(n)
        a[min(i,j):max(i,j)]=1 if j>i else -1
        mat.append(a)
        rhs.append(float(-diff))
    for i,step in enumerate(days):
        for sign in (-1,1):
            a=np.zeros(n)
            a[i],a[-1]=sign,-step
            mat.append(a)
            rhs.append(0.)
    sol=linprog([0.]*(n-1)+[1.],A_ub=mat,b_ub=rhs,bounds=[(None,None)]*(n-1)+[(0,None)])
    assert sol.success
    assert sol.fun+1e-8>=Fmin
    # Exact feasibility at F by closing the difference bounds.
    for i in range(n-1):
        w=Fmin*F(int(seconds[i+1]-seconds[i]),86400)
        arcs.extend([(i,i+1,w),(i+1,i,w)])
    z=[F(0)]*n
    for _ in range(n-1):
        for i,j,w in arcs:z[j]=min(z[j],z[i]+w)
    feasible=all(z[j]<=z[i]+w for i,j,w in arcs)
    assert feasible==(abs(float(Fmin)-sol.fun)<1e-8)
    return float(Fmin),sol.fun

if __name__=='__main__':
    water=field()
    for dq,dh,rated in [(5,2,0),(0,0,0),(10,5,0),(5,2,1)]:
        results={}
        print('scenario',dq,dh,rated)
        for key,items in sorted(water.items()):
            panel=sorted(t for t in items if not rated or t[-1] in {'Good','Excellent'})
            if len(panel)<4:continue
            if 10*max(t[1] for t in panel[1:-1])<11*max(panel[0][1],panel[-1][1]):continue
            results[key]=rates(panel,dq,dh)
            if dq==5 and dh==2 and not rated:print(key,len(panel),*results[key])
        if results:
            print(len(results),sum(f>.01 for f,c in results.values()),sum(c-f>1e-8 for f,c in results.values()),
                  max((f,k) for k,(f,c) in results.items()),max((c-f,k) for k,(f,c) in results.items()))
