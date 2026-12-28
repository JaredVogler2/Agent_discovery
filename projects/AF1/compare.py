"""Check all primary radii and summarize margins to decision thresholds."""
import csv
from collections import defaultdict

def data(f):
    with open(f+'.csv') as file:return list(csv.DictReader(file))

own={(r['id'],r['angle']):r for r in data('radii') if float(r['error'])==.02 and r['angle']!='0'}
audit={(r['id'],r['degree']):r for r in data('independent')}
assert set(audit)==set(own) and len(own)==418
for m in ['boundary','equilibrium']:
    print(m,'maximum absolute discrepancy',f"{max(abs(float(own[k][m])-float(audit[k][m])) for k in own):.8g}")
    relative=max(abs(float(own[k][m])/float(audit[k][m])-1) for k in own)
    print(m,'maximum relative discrepancy',f'{relative:.8g}')
    assert relative<1e-4
for model in ['equilibrium','fixed_P','fixed_Y']:
    rows=[r for r in data('radii') if float(r['error'])==.02]
    baseline=[r for r in rows if r['angle']=='0']
    print(model,'unbounded with two readings',sum(r[model]=='inf' for r in baseline))
    print(model,'best improvement versus side')
    rset=defaultdict(dict)
    for r in rows:
        if r['angle']!='0':rset[r['id']][int(r['angle'])]=float(r[model])
    gains=[1-min(q.values())/min(q[90],q[270]) for q in rset.values()]
    print('at least 5 percent',sum(x>=.05 for x in gains),'max',max(gains))
for e in [.005,.02,.05]:
    rows=[r for r in data('summary') if float(r['error'])==e]
    d=[r for r in data('radii') if float(r['error'])==e and r['angle']!='0']
    print('error',e,'max compromise',max(float(r['ratio']) for r in rows))
    for model,base in [('boundary','L_min'),('equilibrium','E_min')]:
        print('closest near-optimal cutoff',model,min(abs(float(r[model])/float(rows[int(r['id'])][base])-1.001) for r in d))
    print('largest mutual cost',max(min(float(r['E_cost_of_L']),float(r['L_cost_of_E'])) for r in rows))
