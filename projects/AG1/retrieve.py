"""Get only the registered public CDIP station subset. No inference."""
import csv
import hashlib
from pathlib import Path
import urllib.request
base='https://thredds.cdip.ucsd.edu/thredds/dodsC/cdip/archive/100p1/100p1_historic.nc'
times=['waveTime','waveFlagPrimary','waveFlagSecondary']
bands=['waveFrequency','waveBandwidth','waveFrequencyFlagPrimary']
matrices=['waveEnergyDensity','waveMeanDirection','waveA1Value','waveB1Value','waveA2Value','waveB2Value']
ti='[414000:1440:429840]'
fi='[5:1:25]'
request=','.join([k+ti for k in times]+[k+fi for k in bands]+[k+ti+fi for k in matrices])

def download():
    metadata=urllib.request.urlopen(base+'.das',timeout=90).read()
    if b'2026-06-11T16:34:49Z' not in metadata:
        raise RuntimeError('Archive updated. Use frozen subset for reproduction.')
    data=urllib.request.urlopen(base+'.ascii?'+request,timeout=120).read()
    Path('observations.ascii').write_bytes(data)
    Path('station.das').write_bytes(metadata)
    for name,blob in [('station.das',metadata),('observations.ascii',data)]:
        print(name,hashlib.sha256(blob).hexdigest())

def parse():
    lines=Path('observations.ascii').read_text().splitlines()
    def vector(k,n):
        v=lines[1+lines.index(k+'[%d]'%n)].split(', ')
        assert len(v)==n
        return v
    tv=[vector(k,12) for k in times]
    fv=[vector(k,21) for k in bands]
    mm=[]
    for k in matrices:
        assert vector(k+'.waveTime',12)==tv[0]
        assert vector(k+'.waveFrequency',21)==fv[0]
        st=lines.index(k+'.'+k+'[12][21]')+1
        rows=[lines[st+i].split(', ') for i in range(12)]
        assert all(row[0]=='[%d]'%i and len(row)==22 for i,row in enumerate(rows))
        mm.append(rows)
    with open('panel.csv','w') as f:
        w=csv.writer(f,lineterminator='\n')
        w.writerow(['idx','bin',*times,*bands,*matrices])
        for i in range(12):
            for j in range(21):
                w.writerow([414000+1440*i,5+j,*[v[i] for v in tv],*[v[j] for v in fv],
                            *[r[i][j+1] for r in mm]])
if __name__=='__main__':
    import sys
    if '--download' in sys.argv:
        download()
    parse()
