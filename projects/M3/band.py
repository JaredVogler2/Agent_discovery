"""Post-primary wavelength cutoff and blending controls."""
import sys, csv, hashlib, itertools
from pathlib import Path
import numpy as np
from panels import wave, E, mult, A, data, groups, label, population, known
from turns import guaranteed


def full(path):
    raw=path.read_bytes()
    assert hashlib.sha256(raw).hexdigest()==Path('extract.txt').read_text().split()[1]
    head,*rows=raw.decode().splitlines()
    cols=[i for i,c in enumerate(head) if c=='|']
    def parse(row):
        return [row[i+1:j].strip() for i,j in zip(cols,cols[1:])]
    out=[]
    for row in rows[3:]:
        r=dict(zip(parse(head),parse(row)))
        out.append([float(r[k]) for k in 'vu Ju vl Jl lambda Tu gu A dlambda'.split()])
    assert len(out)==4712
    table=np.array(out)
    indices=np.array([np.flatnonzero((table[:,:8]==line).all(1)).item() for line in data])
    return table,indices


def isolation(table,idx,tau,p):
    w,e,g,a,err=table[:,4:].T
    F=a*g/w*np.exp(np.logaddexp((11000-e)/1200,(11000-e)/3000)-tau*(w/2.2)**(-p))
    good=np.flatnonzero(F>=F[idx].max()*.001)
    s=err[idx,None]+err[good]
    safety=(abs(w[idx,None]-w[good])-s)/((w[idx,None]+w[good]+s)/2)
    safety[idx[:,None]==good]=np.inf
    return safety.min(1),err[idx],good[safety.argmin(1)]


def pool(err):
    for triple in itertools.combinations(groups,3):
        sets=[[*itertools.combinations(g,2),*itertools.combinations(g,3)] for g in triple]
        for selected in itertools.product(*sets):
            ids=sorted(sum(selected,()),key=wave.__getitem__)
            word=np.unique(E[ids],return_inverse=True)[1].tolist()
            if not guaranteed(word,1):
                continue
            robust=all(guaranteed(word[:i]+word[i+1:],1) for i in range(len(word)))
            w=wave[ids]
            d=err[ids]
            step=np.diff(w)-d[1:]-d[:-1]
            mean=(w[1:]+w[:-1]+d[1:]+d[:-1])/2
            yield sorted(ids),w[-1],(step/mean).min(),guaranteed(word,2),robust


def main(path):
    table,idx=full(path)
    with open('band.csv','w',newline='') as f,open('neighbors.csv','w',newline='') as g:
        out=csv.writer(f)
        out.writerow('case floor R isolation mode eligible red lines distance weakest ids'.split())
        audit=csv.writer(g)
        audit.writerow('case line dlambda closest_vu Ju vl Jl wavelength fractional_gap'.split())
        for case,tau,p in [('primary',1,1.8),('dust',2,2.2)]:
            y,F=population(1200,3000,tau,p)
            gap,err,near=isolation(table,idx,tau,p)
            for line,n in enumerate(near):
                audit.writerow([case,line+1,err[line],*table[n,:5],gap[line]])
            rows=[]
            for ids,red,sep,two,loss in pool(err):
                d=known(E[ids],y[ids])
                if d>.1:
                    rows.append((red,len(ids),-d,-F[ids].min(),ids,sep,gap[ids].min(),(True,two,loss)))
            rows.sort()
            for floor,R,strict in itertools.product([.01,.001],[100,1000,2700],[0,1]):
                r=[x for x in rows if -x[3]>=floor and x[5]>=1/R and (not strict or x[6]>=1/R)]
                for k,mode in enumerate(['one','two','loss']):
                    valid=[x for x in r if x[-1][k]]
                    cols=['']*5
                    if valid:
                        red,n,d,low,ids,*_=valid[0]
                        cols=[red,n,-d,-low,label(ids)]
                    out.writerow([case,floor,R,strict,mode,len(valid),*cols])
                    if R==1000:
                        print(case,floor,strict,mode,len(valid),*cols)


if __name__=='__main__':
    main(Path(sys.argv[1]))
