"""Read the CWRU 48 kHz table, retain derived envelope peak positions and strengths."""
import csv, hashlib, io, re, subprocess, sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
import numpy as np
from scipy.io import loadmat
from scipy.signal import butter, sosfiltfilt, hilbert, windows

SOURCE='https://engineering.case.edu/bearingdatacenter/48k-drive-end-bearing-fault-data'
FS=48000
N=4*FS
CACHE=Path('scratch')
CACHE.mkdir(exist_ok=True)

def read(url):
    return subprocess.check_output(['curl','--http1.1','--retry-all-errors','-fsSL','--retry','3','--max-time','60',url])

def data(record):
    load,i,label,url=record
    file=CACHE/f'{i}.mat'
    try:
        if not file.exists():file.write_bytes(read(url))
        raw=file.read_bytes()
        mat=loadmat(io.BytesIO(raw))
    except Exception as e:return (record,'',str(type(e)),None,None)
    sha=hashlib.sha256(raw).hexdigest()
    de=[k for k in mat if k.endswith('_DE_time')]
    rpm=[k for k in mat if k.upper().endswith('RPM')]
    if len(de)!=1 or len(rpm)!=1 or mat[rpm[0]].size!=1:
        return record,sha,'fields',None,None
    return record,sha,f'{de[0]} {rpm[0]}',float(mat[rpm[0]].item()),mat[de[0]].ravel()

def peaks(x,rpm):
    f=rpm/60
    sos=butter(4,[1000,4000],btype='bandpass',fs=FS,output='sos')
    e=np.abs(hilbert(sosfiltfilt(sos,x-x.mean())))
    spec=np.abs(np.fft.rfft((e-e.mean())*windows.hann(N,sym=False)))
    for j in range(1,int(26*f*4)+1):
        if spec[j-1]<spec[j]>spec[j+1]:
            idx=np.arange(max(0,j-70),j+71)
            dist=np.abs(idx-j)*15
            band=idx[(8*rpm<=100*dist)&(2*dist<=rpm)]
            med=float(np.median(spec[band]))
            yield j,float(spec[j]),med

def panel(part):
    page=read(SOURCE).decode()
    records=[]
    for u,k in re.findall(r'href="([^"]+\.mat)"[^>]*>(.*?)</a>',page,re.S):
        label=re.sub('<[^>]*>','',k).strip()
        load=int(label[-1])
        if load//2==part:records.append((load,int(Path(u).stem),label,u))
    assert len(records)==26
    seen=set()
    if part:
        with open('runs0.csv') as f:seen={r['signal'] for r in csv.DictReader(f) if r['signal']}
    with open(f'runs{part}.csv','w') as runs,open(f'peaks{part}.csv','w') as lines,ThreadPoolExecutor(3) as ex:
        w,p=[csv.writer(handle,lineterminator='\n') for handle in (runs,lines)]
        w.writerow('load id label url sha256 fields rpm n signal status'.split())
        p.writerow(['id','bin','amplitude','background'])
        for record,sha,fields,rpm,x in ex.map(data,sorted(records)):
            digest=''
            status='ok'
            if x is None:status='unavailable'
            elif not 1600<=rpm<=1900:status='rpm'
            elif len(x)<N or not np.isfinite(x).all():status='signal'
            else:
                digest=hashlib.sha256(x[:N].astype('<f8').tobytes()).hexdigest()
                if digest in seen:status='duplicate'
                else:
                    seen.add(digest)
                    for j,a,b in peaks(x[:N],rpm):p.writerow([record[1],j,a,b])
            print(record[1],status,flush=True)
            w.writerow([*record,sha,fields,rpm,len(x) if x is not None else '',digest,status])

if __name__=='__main__':panel(int(sys.argv[1]))
