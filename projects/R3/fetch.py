"""Download and cache official OOI cruise files without changing their case."""
import concurrent.futures,urllib.request,re,sys,time
from pathlib import Path
cruises={18:'SKQ202304S_2023-03',20:'SKQ202405S_2024-03',21:'SKQ202415S_2024-10'}

def page(c):
    return f'https://rawdata.oceanobservatories.org/files/cruise_data/Endurance/Endurance-{c}_{cruises[c]}/Ship_Data/ctd/proc/'

def get(url):
    for k in range(3):
        try:
            return urllib.request.urlopen(url,timeout=90).read()
        except OSError:
            if k==2:raise
            time.sleep(2)

def download(c):
    root=Path('inputs')/str(c)
    root.mkdir(exist_ok=True,parents=True)
    url=page(c)
    files=[s for s in re.findall('href="([^"]+)"',get(url).decode('latin1'))
           if re.fullmatch(cruises[c].split('_')[0]+r'_\d{3}\.cnv',s,re.I)]
    assert files
    def grab(name):
        if not (root/name).exists():
            data=get(url+name)
            assert b'*END*' in data
            (root/name).write_bytes(data)
        return (root/name).stat().st_size
    with concurrent.futures.ThreadPoolExecutor(3) as pool:
        count=sum(pool.map(grab,files))
    print(c,len(files),count,flush=True)

if __name__=='__main__':
    for c in map(int,sys.argv[1:]):download(c)
