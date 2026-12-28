import csv
from itertools import groupby
from geometry import mp,axes,deg,rz,pitch,trajectory,solar,shadow,spin
from clock import recover

def models():
    with open('inputs.csv') as stream:
        for case,group in groupby(csv.DictReader(stream),key=lambda r:r['case']):
            rows=list(group)
            r=rows[0]
            spec=(r['model'],*(int(r[k]) for k in ('L','M','phi','tilt')))
            T,a,times=trajectory(spec)
            P=[mp.matrix([mp.mpf(row['x']),mp.mpf(row['y']),1]) for row in rows]
            yield int(case),spec,T,a,times,P


def evaluate(case,spec,T,a,times,P):
    B=T*rz(600*spin)
    el,inc,gap,frozen=1,1,0,0
    for t,X in zip(times,P):
        s=solar(spec,a,t+420)[0]
        r=solar(spec,a,t+1020)[0]
        f=solar(spec,a,t+1020,freeze=600)[0]
        el=min(el,(axes*s)[2],(axes*r)[2])
        inc=min(inc,(T*s)[2],(B*r)[2])
        frozen=max(frozen,mp.norm(shadow(B*f)-X,mp.inf))
        gap=max(gap,mp.norm(shadow(B*r)-X,mp.inf))
    eligible=el>=mp.sin(15*deg) and inc>=.30
    out=[case,*spec,int(eligible),float(mp.asin(el)/deg),float(inc)]
    if not eligible:
        return out+['']*9
    anchor=solar(spec,a,0)[0]
    anchor_ok=(axes*anchor)[2]>=mp.sin(15*deg) and (T*anchor)[2]>=.30
    out.extend([int(anchor_ok),float(gap),int(gap<=mp.mpf('.10')),float(frozen)])
    assert frozen<mp.mpf('1e-9')
    if spec[0]=='circle':
        ans=recover(spec,a,times,P[:6])
        if ans is not None:
            tau,R,g,e,det=ans
            out.extend([float(abs(tau-420)),float(mp.norm(T-R)),float(mp.norm(pitch-g)),float(e),float(det)])
    return out+['']*(18-len(out))


if __name__=='__main__':
    with open('geometry.csv','w',newline='') as f:
        w=csv.writer(f,lineterminator='\n')
        w.writerow('case model L M phi tilt eligible min_elev min_cos anchor gap ambiguous frozen clock_error pose_error tip_error fit_error det'.split())
        for args in models():
            w.writerow(evaluate(*args))
