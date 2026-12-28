"""Direct channel matching and first-failure audit."""
import csv,gzip
from datetime import datetime,timezone
from fractions import Fraction as Q
from collections import Counter,defaultdict
from fetch import SITES


def load(name):
    with gzip.open(name+'.csv.gz','rt') as f:
        seen=set()
        for r in csv.DictReader(f):
            assert r['id'] not in seen
            seen.add(r['id'])
            s=r['monitoring_location_id'].removeprefix('USGS-')
            t=datetime.fromisoformat(r['time']).astimezone(timezone.utc)
            assert s in SITES and 2000<=t.year<=2024 and r['field_visit_id']
            yield s,r['field_visit_id'],t,r


def write(name,cols,rows):
    with open(name,'w',newline='') as f:
        csv.writer(f,lineterminator='\n').writerows([cols.split(),*rows])


def match(s,v,t,group,channels):
    if len(group['Discharge'])!=1 or len(group['MeanGageHeight'])!=1:return 'ambiguous'
    q,h=group['Discharge'][0],group['MeanGageHeight'][0]
    assert q['unit_of_measure']=='ft^3/s' and h['unit_of_measure']=='ft'
    assert q['parameter_code']=='00060' and h['parameter_code']=='00065'
    if any(r['approval_status']!='Approved' for r in [q,h]):return 'unapproved'
    if q['qualifier'] or h['qualifier']:return 'qualified'
    try:flow,stage=Q(q['value']),Q(h['value'])
    except ValueError:return 'nonnumeric'
    if flow<=0:return 'nonpositive'
    chosen=[r for tt,r in channels if len(channels)==1 or tt==t]
    if not chosen:return 'missing_channel'
    numbers={r['measurement_number'] for r in chosen}
    if len(numbers)>1 or (len(chosen)>1 and not all(numbers)):return 'mixed_measurements'
    methods={r['channel_measurement_type'] for r in chosen}
    if len(methods)!=1 or not methods<={'adcp','point_velocity'}:return 'indirect'
    assert all(r['channel_flow_unit']=='ft^3/s' for r in chosen)
    try:values=[Q(r['channel_flow']) for r in chosen]
    except ValueError:return 'bad_flow'
    if min(values)<=0:return 'bad_flow'
    if abs(sum(values)-flow)>flow/100:return 'mismatch'
    return [s,t.isoformat(),v,q['value'],h['value'],h['vertical_datum'],q['measurement_rated'],
            next(iter(methods)),len(chosen),next(iter(numbers)),sum(values),q['id'],h['id']]


def main():
    visits=defaultdict(list)
    audit=defaultdict(Counter)
    for s,v,t,r in load('channel'):
        visits[s,v].append((t,r))
        audit[s]['channels']+=1
    pairs=defaultdict(lambda:defaultdict(list))
    for s,v,t,r in load('field'):
        audit[s]['fields']+=1
        if r['reading_type'] in ('Discharge','MeanGageHeight'):
            pairs[s,v,t][r['reading_type']].append(r)
        else:audit[s]['other']+=1
    reasons='ambiguous unapproved qualified nonnumeric nonpositive missing_channel mixed_measurements indirect bad_flow mismatch duplicate kept'.split()
    candidates=[]
    for (s,v,t),g in sorted(pairs.items()):
        audit[s]['pair_groups']+=1
        a=match(s,v,t,g,visits[s,v])
        if isinstance(a,str):audit[s][a]+=1
        else:candidates.append(a)
    counts=Counter(tuple(r[:2]) for r in candidates)
    kept=[]
    for r in sorted(candidates):
        s=r[0]
        if counts[tuple(r[:2])]>1:audit[s]['duplicate']+=1
        else:
            audit[s]['kept']+=1
            kept.append(r)
    cols=['channels','fields','other','pair_groups',*reasons]
    for c in audit.values():assert c['pair_groups']==sum(c[k] for k in reasons)
    write('observations.csv','site time visit flow stage datum quality method channels number channel_flow discharge_id stage_id',kept)
    write('audit.csv','site '+' '.join(cols),([s,*(audit[s][k] for k in cols)] for s in sorted(SITES)))
    print('pairs',len(kept),'methods',Counter(r[7] for r in kept),'quality',Counter(r[6] for r in kept))


if __name__=='__main__':main()
