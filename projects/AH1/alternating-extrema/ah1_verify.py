"""Independent AH1 construction, exact replay, and adversarial real-SMT tests.
Run with Python 3.10+, NumPy and libz3 (or pip install numpy z3-solver).
No AH1 source imports. Use --help for the pinned archive input option.
"""
import argparse, csv, ctypes as C, ctypes.util, hashlib, json, os, sys
from pathlib import Path
from itertools import accumulate, product
from collections import Counter
import numpy as np

PIN = '69539c78385170cac5349f9a1468beae8061345b'
DIGEST = dict(profiles='5caca69cec74101cd1b9a0bb8ff6ec51fa1aa38ee4ef4706cef3ba512afa5e1f',
              results='ab6bf798bef7e9fbc4b8cbff3f0aaac8cab11c905f004af0df577fdbfe8bf6c5',
              independent='895fd8605018384111a32d4ca16ec38db2a2926e81a857d9ea7ca21a58753681')
# Instance = (finite integer boxes, edge intervals, stages, inclusive horizon).
# Stage = (sign, per-site additive offsets, window, strict). Scale rational
# inputs to integers first. All searches start at zero for this experiment.

def tight(box,edge):
    lo,hi=map(list,zip(*box))
    for i,(p,q) in enumerate(edge):
        lo[i+1]=max(lo[i+1],lo[i]+p)
        hi[i+1]=min(hi[i+1],hi[i]+q)
    for i in reversed(range(len(edge))):
        p,q=edge[i]
        lo[i]=max(lo[i],lo[i+1]-q)
        hi[i]=min(hi[i],hi[i+1]-p)
    if any(a>b for a,b in zip(lo,hi)): return None
    return lo,hi

def oriented(bounds,stage):
    sign,c,_,_=stage
    l,h=bounds if sign==1 else bounds[::-1]
    return ([sign*t+k for t,k in zip(l,c)],[sign*t+k for t,k in zip(h,c)])

def construct(case):
    box,edge,stages,H=case
    bounds=tight(box,edge)
    if bounds is None: return None
    n=len(box)
    D=n+1                         # witness numerator scale, epsilon=1/D
    cuts=[]; y=[]
    for r,stage in enumerate(stages):
        if len(y)>H: break
        s,c,w,strict=stage
        assert H+w<n and (not r or stages[r-1][0]==-s)
        for i,(p,q) in enumerate(edge):
            assert min(s*p,s*q)<c[i]-c[i+1]<max(s*p,s*q)
        L,U=oriented(bounds,stage)
        a=len(y)
        m=U[a]
        for i in range(a,n):
            m=min(m,U[i])
            v=U[i]*D if i==a else min(U[i]*D,v-int(not strict))
            x=max(D*L[i],v)
            y.append(s*(x-D*c[i]))
            if i<=H:
                f=min(L[i+1:i+1+w])
                if (m<f if strict else m<=f):
                    assert x<=D*m
                    cuts.append(i)
                    break
        else: break                # no cut, entire suffix already constructed
    # After last successful cut, follow its lower envelope in that orientation.
    y.extend(s*(L[i]-c[i])*D for i in range(len(y),n))
    return cuts,y,D

def replay(case,result):
    box,edge,stages,H=case
    cuts,y,D=result
    assert len(y)==len(box)
    assert all(p*D<=v<=q*D for (p,q),v in zip(box,y))
    assert all(p*D<=b-a<=q*D for (p,q),a,b in zip(edge,y,y[1:]))
    seen=[]
    for i in range(H+1):
        if len(seen)==len(stages): break
        s,c,w,strict=stages[len(seen)]
        if all(s*(y[j]-y[i])+D*(c[j]-c[i])>=int(strict)
               for j in range(i+1,i+w+1)):
            seen.append(i)
    assert seen==cuts,(case,seen,result)

# SMT oracle. The inputs to this part are only raw boxes, edges, stages, H
# and the proposed indices. No envelopes, perturbed numbers or witness data.
# B[r,i] means the first r+1 events have occurred by i in a single profile.
def smt(case,indices):
    box,edge,stages,H=case
    def num(x): return str(x) if x>=0 else f'(- {-x})'
    def band(t,a,b): return f'(assert (and (<= {num(a)} {t}) (<= {t} {num(b)})))'
    def B(r,i): return 'true' if r<0 else 'false' if i<0 else f'b{r}_{i}'
    def group(op,lst): return f'({op} {" ".join(lst)})' if lst else ('false' if op=='or' else 'true')
    lines=['(reset)','(set-logic QF_LRA)']
    for i,(a,b) in enumerate(box):
        lines.extend([f'(declare-const t{i} Real)',band(f't{i}',a,b)])
    for i,(a,b) in enumerate(edge):
        lines.append(band(f'(- t{i+1} t{i})',a,b))
    if indices is None: return '\n'.join(lines+['(check-sat)']),['unsat']
    for r,(s,c,w,strict) in enumerate(stages):
        op=('<' if strict else '<=') if s==1 else ('>' if strict else '>=')
        for i in range(H+1):
            terms=[f'({op} (- t{i} t{j}) {num(s*(c[j]-c[i]))})' for j in range(i+1,i+1+w)]
            rec=f'(or {B(r,i-1)} (and {B(r-1,i-1)} {group("and",terms)}))'
            lines.extend([f'(declare-const {B(r,i)} Bool)',f'(assert (= {B(r,i)} {rec}))'])
    late=[]; exact=[]
    for r,b in enumerate(indices):
        late.append(f'(not {B(r,b)})')
        exact.extend([B(r,b),f'(not {B(r,b-1)})'])
    if len(indices)<len(stages): exact.append(f'(not {B(len(indices),H)})')
    for cond in [group('or',late),group('and',exact)]:
        lines.extend(['(push 1)',f'(assert {cond})','(check-sat)','(pop 1)'])
    return '\n'.join(lines),['unsat','sat']

class Oracle:
    def __init__(self):
        try:
            import z3
            lib=z3.z3core._lib if hasattr(z3.z3core,'_lib') else None
            if lib is None:
                root=Path(z3.__file__).parent/'lib'
                lib=C.CDLL(str(next(p for p in root.iterdir() if p.name in
                                    ['libz3.so','libz3.dylib','libz3.dll'])))
        except (ImportError,StopIteration,OSError):
            lib=C.CDLL(os.environ.get('Z3_LIBRARY') or ctypes.util.find_library('z3') or 'libz3.so.4')
        self.z=lib
        ptr=C.c_void_p; string=C.c_char_p
        for name,ret,args in [('mk_config',ptr,[]),('mk_context',ptr,[ptr]),
                              ('del_config',None,[ptr]),('del_context',None,[ptr]),
                              ('get_full_version',string,[]),('eval_smtlib2_string',string,[ptr,string])]:
            f=getattr(lib,'Z3_'+name); f.argtypes=args; f.restype=ret
        cfg=lib.Z3_mk_config()
        self.ctx=lib.Z3_mk_context(cfg)
        lib.Z3_del_config(cfg)
        self.version=lib.Z3_get_full_version().decode()
    def run(self,case,cuts,control=False):
        src,expect=smt(case,cuts)
        got=self.z.Z3_eval_smtlib2_string(self.ctx,src.encode()).decode().split()
        if control: expect=['unsat','unsat']
        if got!=expect:
            Path('failure.smt2').write_text(src)
            raise RuntimeError((case,cuts,expect,got))
    def close(self): self.z.Z3_del_context(self.ctx)

def random_cases(count):
    rng=np.random.default_rng(68014)
    def draw(a,b): return int(rng.integers(a,b+1))
    for j in range(count):
        n=draw(8,18)
        edge=[(-draw(2,6),draw(2,6)) for _ in range(n-1)]
        path=list(accumulate([draw(p,q) for p,q in edge],initial=0))
        width=[(draw(0,3),draw(0,3)) for _ in path]
        width[0]=(0,0); width[-1]=(1,2)
        box=[(t-l,t+h) for t,(l,h) in zip(path,width)]
        stages=[]; s=draw(0,1)*2-1
        for k in range(draw(3,6)):
            c=list(accumulate([draw(-1,1) for _ in edge],initial=0))
            stages.append((s,c,draw(1,4),bool(draw(0,1)))); s=-s
        yield box,edge,stages,n-1-max(r[2] for r in stages)

def tests(oracle,cases):
    counts=Counter()
    for j,case in enumerate(cases):
        result=construct(case)
        assert result is not None
        replay(case,result)
        cuts=result[0]
        oracle.run(case,cuts)
        counts['cases']+=1; counts['cuts']+=len(cuts)
        counts['joins_between_hits']+=max(0,len(cuts)-1)
        counts['all_forced' if len(cuts)==len(case[2]) else 'missing_stage']+=1
        if len(cuts)>=3: counts['at_least_three']+=1
        if len(cuts) and len(cuts)<len(case[2]): counts['failure_after_hit']+=1
    return dict(counts)

def tiny():
    # Fully cross all interval boxes over {0,1}, mixed ties and two windows.
    n=5
    for box in product([(0,0),(0,1),(1,1)],repeat=n):
        for strict in product([False,True],repeat=3):
            for w in [(1,2,1),(2,1,2)]:
                yield box,[(-1,1)]*4, [((-1)**k,[0]*n,w[k],strict[k]) for k in range(3)],2

def controls(oracle):
    # Here both predicted prefixes have correct upper bounds but no matching
    # missing-stage witness. Prove completion instead of merely replaying.
    for box,edges,signs,pred in [
            ([(0,0),(-1,1),(0,2),(1,1)],[(-1,1)]*3,[1,1],[1]),
            ([(0,1),(0,1)],[(0,1)],[1],[])]:
        n=len(box)
        case=(box,edges,[(s,[0]*n,1,False) for s in signs],n-2)
        oracle.run(case,pred,control=True)
        oracle.run(case,pred+[n-2])
    return 'both out-of-scope predictions refuted'

def fixed_triple(case):
    box,edge,stages,H=case
    bounds=tight(box,edge)
    a=0
    for stage in stages:
        L,U=oriented(bounds,stage)
        _,_,w,strict=stage
        for i in range(a,H+1):
            if U[i]+int(strict)<=min(L[i+1:i+w+1]):
                a=i+1; break
        else: return False
    return True

def archive(folder,oracle,output):
    def rows(name):
        f=folder/(name+'.csv')
        assert hashlib.sha256(f.read_bytes()).hexdigest()==DIGEST[name], f
        with f.open(newline='') as fp: return list(csv.DictReader(fp))
    panel=rows('profiles')
    samples={(r['station'],r['date']):list(map(int,r['grid_centi_C'].split()))
             for r in panel if r['status']=='eligible'}
    prior={(r['station'],r['date']):r for r in rows('independent')}
    assert len(panel)==180 and len(samples)==176 and samples.keys()==prior.keys()
    samples['synthetic','control']=list(accumulate(
        [-150]*16+[50]*12+[-200]*12+[50]*24,initial=0))
    settings={'primary':(2,10),'full':(1,10),'sparse':(4,10),'zero':(2,0)}
    refs={(r['station'],r['date'],r['setting']):r for r in rows('results')
          if r['setting']!='endpoint'}
    assert len(refs)==len(samples)*4
    counts={k:Counter() for k in settings}
    P=(1,[50*i for i in range(65)],8,False)
    R=(-1,[-75*i for i in range(65)],4,True)
    with output.open('w',newline='') as fp:
        wr=csv.writer(fp)
        wr.writerow(['station','date','setting','conclusion','fixed_triple','cuts_index0',
                     'denominator','temperature_numerators_centi_C'])
        for key,t in samples.items():
            assert len(t)==65
            for name,(step,tol) in settings.items():
                agg=counts[name]
                ref=refs[key+(name,)]
                # Unobserved sites are bounded redundantly from the first retained level.
                box=[(v-tol,v+tol) if i%step==0 else (t[0]-tol-350*i,t[0]+tol+350*i)
                     for i,v in enumerate(t)]
                case=box,[(-350,350)]*64,[P,R,P],56
                result=construct(case)
                if oracle: oracle.run(case,None if result is None else result[0])
                assert (result is None)==(ref['status']=='infeasible'),key
                if name=='primary' and key in prior:
                    old=prior[key]
                    assert (result is None)==(old['possible_double']==old['possible_no_double']=='0')
                    if result: assert (len(result[0])==3)==(old['possible_no_double']=='0')
                if result is None:
                    agg['infeasible']+=1
                    wr.writerow([*key,name,'infeasible','','','',''])
                    continue
                replay(case,result)
                cuts,y,D=result
                fixed=fixed_triple(case)
                forced=len(cuts)==3
                assert forced==(ref['status']=='double') and fixed==bool(int(ref['fixed'])),(key,name,cuts,ref)
                if forced:
                    assert [6000+250*cuts[j] for j in (0,2)]==[int(ref[k]) for k in ('first_max','second_max')]
                agg['forced' if forced else 'not_forced']+=1
                agg['fixed']+=int(fixed)
                if key[0]=='synthetic':
                    assert forced
                    agg['synthetic_indices']=cuts
                    agg['synthetic_fixed']=fixed
                wr.writerow([*key,name,'forced' if forced else 'not_forced',int(fixed),
                             ' '.join(map(str,cuts)),D,' '.join(map(str,y))])
    return {k:dict(v) for k,v in counts.items()}

def main():
    if not __debug__: raise RuntimeError('Run without -O so assertions are active')
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--input',type=Path,help=f'projects/AH1 from Agent_discovery at {PIN}')
    p.add_argument('--random',type=int,default=1500)
    p.add_argument('--skip-tiny',action='store_true')
    p.add_argument('--field-smt',action='store_true',help='also challenge every archive row with Z3')
    p.add_argument('--out',type=Path,default=Path('rerun'))
    a=p.parse_args()
    if a.field_smt and not a.input: p.error('--field-smt needs --input')
    a.out.mkdir(exist_ok=True,parents=True)
    o=Oracle()
    res={'numpy':np.__version__,'python':sys.version.split()[0],'z3':o.version,
         'seed':68014,'controls':controls(o),'random':tests(o,random_cases(a.random))}
    if not a.skip_tiny: res['tiny']=tests(o,tiny())
    if a.input:
        res['pin']=PIN
        res['field_smt']=a.field_smt
        res['archive_including_synthetic']=archive(a.input,o if a.field_smt else None,a.out/'witnesses.csv')
    o.close()
    val=json.dumps(res,indent=2,sort_keys=True)
    print(val)
    (a.out/'summary.json').write_text(val+'\n')

if __name__=='__main__': main()
