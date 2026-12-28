"""Quantify sensitivity of paired threshold-exceedance duration to hourly origin."""
import calendar
import csv
from itertools import product, pairwise
from pathlib import Path
from retrieve import STATIONS

HERE = Path(__file__).resolve().parent
DESIGNS = {'primary':2, 'strict':3, 'minus50':1, 'plus50':4}


def counts(bits):
    """Reference is measured in tenths of an hour, samples in hours."""
    reference = bits.count('1')
    phases = [bits[i::10].count('1') for i in range(10)]
    runs = ('0'+bits).count('01')
    assert reference == sum(phases)
    assert max(abs(10*x-reference) for x in phases) <= 9*runs
    return reference,phases,runs


def contrast(a,b):
    ref = a[0]-b[0]
    differences = [x-y for x,y in zip(a[1],b[1])]
    assert sum(differences)==ref
    reversals = [i*6 for i,d in enumerate(differences) if ref*d<0]
    ties = [i*6 for i,d in enumerate(differences) if d==0]
    independent = [x-y for x,y in product(a[1],b[1])]
    return ref,differences,reversals,ties,independent


def test():
    words = 0
    for length in range(1,15):
        for word in product('01',repeat=length):
            bits = ''.join(word)
            total,phases,runs = counts(bits)
            assert runs==sum(bool(piece) for piece in bits.split('0'))
            assert phases==[sum(int(bits[j]) for j in range(i,length,10)) for i in range(10)]
            words += 1
    ref,d,reversed_at,ties,_ = contrast(counts('1000000000'),counts('0110000000'))
    assert ref==-1 and d[0]==1 and reversed_at==[0] and len(ties)==7
    print('Word checks',words)


def field(hourly=False, holdout=False):
    values = {}
    years = (2025,) if holdout else (2022,2023,2024)
    source = 'holdout' if holdout else 'snapshot'
    with (HERE/source/'categories.csv').open() as f:
        for row in csv.DictReader(f):
            station,date,levels = row['station'],row['utc_day'],row['codes']
            assert station in STATIONS and (station,date) not in values
            assert len(levels)==240 and set(levels)<=set('01234?')
            values[station,date] = levels
    with (HERE/'metadata.csv').open() as f:
        metadata = {r['station']:tuple(int(r[k]) for k in ['threshold_mm','MHHW_mm','GT_mm'])
                    for r in csv.DictReader(f)}
        assert metadata==STATIONS
        for threshold,mhhw,gt in metadata.values():
            assert abs(100*(threshold-mhhw-500)-4*gt)<=200
    expected = {f'{y}-{m:02}-{d:02}' for y in years
                for m in range(1,13) for d in range(1,calendar.monthrange(y,m)[1]+1)}
    assert set(values)==set(product(STATIONS,expected))
    units = 'hours' if hourly else 'days'
    prefix = ('holdout_' if holdout else '') + ('hourly_' if hourly else '')
    print(prefix or 'complete_days')
    if hourly:
        values = {(st,f'{day}T{h:02}'):line[10*h:10*(h+1)]
                  for (st,day),line in values.items() for h in range(24)}
        expected = {f'{day}T{h:02}' for day in expected for h in range(24)}
    matches = [['A','B','year',units,'scheduled','eligible','excluded_utc_hours' if hourly else 'excluded_utc_dates']]
    results = [['design','A','B','year',units,'eligible','refA_tenths','refB_tenths',
                'runsA','runsB','A_hours','B_hours','diff_tenths','diff_hours',
                'reversal_minutes','tie_minutes','max_error_tenths','indep_reverse',
                'indep_tie','indep_max_error_tenths']]
    for a,b in pairwise(STATIONS):
        for y in years:
            days = sorted(d for d in expected if d.startswith(str(y)))
            omitted = [d for d in days if '?' in values[a,d] or '?' in values[b,d]]
            keep = sorted(set(days)-set(omitted))
            eligible = int(100*len(keep)>=95*len(days))
            matches.append([a,b,y,len(keep),len(days),eligible,' '.join(omitted)])
            for name,level in DESIGNS.items():
                trans = str.maketrans('01234','0'*level+'1'*(5-level))
                x,z = [counts(''.join(values[site,d] for d in keep).translate(trans))
                       for site in (a,b)]
                ref,d,rev,ties,ind = contrast(x,z)
                results.append([name,a,b,y,len(keep),eligible,x[0],z[0],x[2],z[2],
                                x[1],z[1],ref,d,rev,ties,max(abs(10*j-ref) for j in d),
                                sum(ref*j<0 for j in ind),ind.count(0),
                                max(abs(10*j-ref) for j in ind)])
    for name,rows in [('coverage',matches),('results',results)]:
        with (HERE/(prefix+name+'.csv')).open('w', newline='') as f:
            out = csv.writer(f,lineterminator='\n')
            for row in rows:
                out.writerow(' '.join(map(str,x)) if isinstance(x,list) else x for x in row)
    for design in DESIGNS:
        rows = [r for r in results if r[0]==design and r[5]==1]
        print(design,'eligible',len(rows),'reversals',sum(len(r[14]) for r in rows),
              'affected',sum(bool(r[14]) for r in rows),'minute00',sum(0 in r[14] for r in rows),
              'ties',sum(len(r[15]) for r in rows),'reference ties',sum(r[12]==0 for r in rows),
              'max error (0.1 h)',max((r[16] for r in rows),default=None))
        if design=='primary':
            print('Independent origins reversed, tied, max error (0.1 h)',
                  sum(r[17] for r in rows),sum(r[18] for r in rows),
                  max((r[19] for r in rows),default=None))


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError('Enable assertions')
    test()
    field()
    field(hourly=True)
    field(holdout=True)
    field(hourly=True, holdout=True)
