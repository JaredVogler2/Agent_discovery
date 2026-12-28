"""Optional check on local CWRU cache. No waveform redistribution."""
from pathlib import Path
import hashlib,csv
import numpy as np
from scipy.signal import butter,sosfiltfilt,find_peaks
from scipy.io import loadmat
from collections import defaultdict
n=192000
taper=.5-.5*np.cos(2*np.pi*np.arange(n)/n)
sos=butter(4,[1/24,1/6],btype='bandpass',output='sos')
for part in (0,1):
    expected=defaultdict(dict)
    with open(f'peaks{part}.csv') as f:
        for r in csv.DictReader(f):
            expected[r['id']][int(r['bin'])]=float(r['amplitude']),float(r['background'])
    total=eligible=0
    with open(f'runs{part}.csv') as f:
        for row in csv.DictReader(f):
            key=row['id']
            path=Path('scratch')/(key+'.mat')
            assert hashlib.sha256(path.read_bytes()).hexdigest()==row['sha256']
            if row['status']!='ok':continue
            eligible+=1
            x=loadmat(path)[row['fields'].split()[0]].squeeze()[:n]
            y=np.fft.fft(sosfiltfilt(sos,x-x.mean()))
            y[1:n//2]*=2
            y[n//2+1:]=0
            env=abs(np.fft.ifft(y))
            spectrum=abs(np.fft.fft((env-env.mean())*taper))[:n//2]
            speed=float(row['rpm'])/15
            peaks=find_peaks(spectrum)[0]
            selected=peaks[peaks<=26*speed]
            assert set(selected)==set(expected[key])

            offsets=np.arange(-70,71)
            offsets=offsets[(abs(offsets)>=.08*speed)&(abs(offsets)<=.5*speed)]
            for j in selected:
                indices=j+offsets
                noise=np.median(spectrum[indices[indices>=0]])
                assert np.allclose([spectrum[j],noise],expected[key][j],atol=1e-8,rtol=1e-9)
            total+=len(selected)
    print(part,eligible,total)
