"""Registered numerical checks. Closed expressions versus raw transformed samples."""
from itertools import groupby
import csv
from math import pi
import numpy as np
from scipy.signal import welch
from models import ROOT,SETTINGS,save,transfer,delta,root

def sweep():
    for N in (16,32,64,128,256):
        i=np.arange(N)
        win=.5-.5*np.cos(2*pi*i/N)
        phases=np.arange(4)[:,None]*pi/2
        errs=np.zeros(4)
        signs=0
        for j in range(N*16+1):
            u=j/32
            vals=np.cos(2*pi*i*u/N+phases)
            def spectrum(x):
                return np.mean(abs(np.fft.rfft(win*x,axis=-1))**2,axis=0)*16/N**2
            v=spectrum(vals)
            d=spectrum(vals-vals.mean(axis=1,keepdims=True))
            raw,corrected=transfer(N,u)
            change=delta(N,u)
            if abs(change)>1e-12:
                assert change*(d[1]-v[1])>0,(N,u)
                signs+=1
            errs=np.maximum(errs,[abs(raw-v[1]),abs(corrected-d[1]),abs(change-d[1]+v[1]),
                                 max(abs(v[2:-1]-d[2:-1]))])
        print(N,root(N),signs,errs)
        assert max(errs)<=1e-10
        yield N,root(N),N*16+1,signs,*errs

def remote():
    for m in range(4,15):
        N=2**m
        raw,d=transfer(N,N/2-.5)
        relative=d/raw*5*pi**6/N**6-1
        if N>=1024:
            assert abs(relative)<.01
        yield N,raw,d,d/raw,relative

def analyze():
    details=[]
    results=[]
    with (ROOT/'raw.csv').open() as fp:
        for (N,label),rows in groupby(csv.DictReader(fp),lambda r:(int(r['N']),r['label'])):
            items=list(rows)
            u=np.fromstring(items[0]['cycles'],sep=' ')
            amp=np.fromstring(items[0]['amplitudes'],sep=' ')
            phase=np.array([np.fromstring(r['phase_indices'],sep=' ') for r in items])*pi/4
            t=np.arange(N*9//2)
            x=sum(b*np.cos(2*pi*f*t[None,:]/N+phase[:,j,None]) for j,(b,f) in enumerate(zip(amp,u)))
            forecast=np.array([sum(b**2*.5*np.array(transfer(N,f,k)) for b,f in zip(amp,u))
                               for k in range(1,6)])
            for mode,window,count in SETTINGS:
                def run(detrend):
                    return welch(x[:,:(count+1)*N//2],window=window,nperseg=N,noverlap=N//2,
                                 detrend=detrend,scaling='spectrum',average='mean')[1]
                p,q=run(False),run('constant')
                if mode=='box':
                    assert np.max(abs(p[:,1:]-q[:,1:]))<1e-10
                margins=[]
                for power in (p,q):
                    margins.extend([power[:,1]-power[:,2],power[:,4]-power[:,3],power[:,4]-power[:,5]])
                peak=np.min(margins,axis=0)
                diff=p[:,1]-p[:,4]
                diff2=q[:,1]-q[:,4]
                sg=1 if label=='A' else -1
                sg2=-sg if label!='control' else sg
                passed=(peak>1e-12)&(sg*diff>1e-12)&(sg2*diff2>1e-12)
                flips=(diff*diff2<0)&(np.minimum(abs(diff),abs(diff2))>1e-12)&(peak>1e-12)
                err=None
                if mode=='primary':
                    err=max(np.max(abs(s[:,1:6]-forecast[:,i])) for i,s in enumerate((p,q)))
                    for k in range(5):
                        details.append((N,label,k+1,*forecast[k]))
                    assert err<1e-10,(N,label,err)
                results.append((N,label,mode,len(items),int(sum(peak>1e-12)),int(sum(flips)),int(sum(passed)),
                                peak.min(),diff.min(),diff.max(),diff2.min(),diff2.max(),err))
    save('comparisons.csv','N label mode phases both_peaks reversals pass_order min_peak_margin raw_min raw_max adjusted_min adjusted_max error',results)
    save('spectra.csv','N label bin raw adjusted',details)
    for mode,_,_ in SETTINGS:
        for label in ('A','B','C','control'):
            a=[r for r in results if r[2]==mode and r[1]==label]
            print(mode,label,*[sum(r[i] for r in a) for i in range(3,7)])
    assert all(r[3]==r[6] for r in results if r[2]=='primary')

if __name__=='__main__':
    save('grid.csv','N crossover tones sign_checks raw_error adjusted_error delta_error higher_bin_error',sweep())
    save('remote.csv','N raw adjusted ratio relative_error',remote())
    analyze()
