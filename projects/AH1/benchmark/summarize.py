"""Replay stored trajectories, check complete blocks, and summarize matched timings.

Run 'python3 -B summarize.py results' in this directory. A fresh run may
give different outcomes for the original solver. Report them as observed.
"""
import csv
import hashlib
import json
import sys
from collections import defaultdict
from pathlib import Path
from statistics import median
from smt_bench import AH1, cases, load_verifier


def main(root):
    V=load_verifier(AH1)
    panel=dict(cases())
    assert len(panel)==40
    meta=json.loads((root/'smt_meta.json').read_text())
    digest=hashlib.sha256(json.dumps(list(panel.items()),separators=(',',':')).encode()).hexdigest()
    assert digest==meta['panel_sha256']
    for path,k in [(Path(V.__file__),'verifier_sha256'),(Path(__file__).parent/'smt_bench.py','benchmark_sha256')]:
        assert hashlib.sha256(path.read_bytes()).hexdigest()==meta[k]
    cuts={key:V.construct(case)[0] for key,case in panel.items()}
    with (root/'certificates.csv').open() as f:
        cert={r['case']:r for r in csv.DictReader(f)}
    assert set(cert)==set(panel)
    groups={'all':list(panel),'synthetic':list(panel)[:24],'field':list(panel)[24:]}
    stats={'complete_vectors':{g:sum(len(cuts[k])==len(panel[k][2]) for k in keys)
                               for g,keys in groups.items()}}
    methods=('greedy','heap','marker','highs')
    table=[]
    for name,path,order in [('initial','initial/compare_runs.csv',methods),
                            ('supplementary','compare_runs.csv',methods),
                            ('smt','smt_runs.csv',('greedy','QF_LRA','QF_RDL'))]:
        times=defaultdict(list)
        seen=set()
        wrong=[]
        with (root/path).open() as f:
            for r in csv.DictReader(f):
                k,m,rep=r['case'],r['method'],int(r['round'])
                assert k in panel and m in order and rep in (1,2,3) and (k,m,rep) not in seen
                seen.add((k,m,rep))
                assert order[(int(r['position'])+rep+list(panel).index(k)-2)%len(order)]==m
                assert r['status']=='ok',r
                b=list(map(int,r['cuts'].split()))
                D=int(r['denominator'])
                assert D>0
                V.replay(panel[k],(b,list(map(int,r['numerators'].split())),D))
                if m=='highs':
                    info=json.loads(r['diagnostic'])
                    assert info['status']==0 and info['gap']==0
                    score=sum(panel[k][-1]+1-i for i in b)
                    bound=int(cert[k]['audited_feasible_cost'])
                    assert bound==sum(panel[k][-1]+1-i for i in cuts[k])
                    if name=='initial' and rep==1:
                        assert score==int(cert[k]['first_run_cost'])
                        assert score-bound==int(cert[k]['excess'])
                if b!=cuts[k]:
                    assert name=='initial' and m=='highs' and score>bound,(name,k,m,rep)
                    wrong.append(k)
                batch=int(r.get('batch','1'))
                assert batch==(1 if name=='smt' or m=='highs' else 11)
                times[k,m].append(int(r.get('wall_ns') or r['total_ns'])/batch/1e6)
        assert len(seen)==3*len(order)*len(panel)
        stats[name]=dict(rows=len(seen),worse_reported_optima=len(wrong),
                         cases_with_worse_optima=len(set(wrong)))
        for m in order:
            if name=='initial' and m=='highs':
                continue  # Never mix the disputed timings into a comparison.
            ms={k:median(times[k,m]) for k in panel}
            ratio={k:ms[k]/median(times[k,'greedy']) for k in panel}
            scatter={k:max(times[k,m])/min(times[k,m]) for k in panel}
            for k in panel:
                case=panel[k]
                table.append([name,m,k,len(case[0]),max(s[2] for s in case[2]),len(case[2]),
                              ' '.join(map(str,cuts[k])),f'{ms[k]:.6f}',f'{ratio[k]:.4f}',f'{scatter[k]:.4f}'])
            stats[name][m]={g:dict(ms=round(median(ms[k] for k in keys),6),
                                   relative=round(median(ratio[k] for k in keys),4),
                                   spread=round(median(scatter[k] for k in keys),4),
                                   faster=sum(ratio[k]<1 for k in keys))
                            for g,keys in groups.items()}
    with (root/'summary.csv').open('w',newline='') as f:
        out=csv.writer(f,lineterminator='\n')
        out.writerow('campaign method case n max_width stages cuts median_ms paired_ratio max_over_min'.split())
        out.writerows(table)
    (root/'summary.json').write_text(json.dumps(stats,indent=2)+'\n')
    print(json.dumps(stats,indent=2))


if __name__=='__main__':
    if not __debug__:
        raise RuntimeError('Assertions required')
    main(Path(sys.argv[1]) if len(sys.argv)>1 else Path('results'))
