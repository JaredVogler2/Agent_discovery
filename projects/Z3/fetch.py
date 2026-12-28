"""Extract the three public A-weighted summary columns. No audio or locations."""
import csv,datetime,collections,hashlib,io,gzip,json,subprocess,zipfile,concurrent.futures

meta='https://data.smartdublin.ie/api/3/action/package_show?id=ambient-sound-monitoring-network'

def get(url):
    return subprocess.check_output(['curl','-fsSL','--max-time','80','--retry','2',url])

def extract(info):
    site=info['name'][:-8].rstrip('-')
    data=get(info['url'])
    stats=collections.Counter()
    rows={}
    if not zipfile.is_zipfile(io.BytesIO(data)):
        assert len(data)==181 and b'502 Bad Gateway' in data
        stats['bad_archive']=1
        return site,info['url'],hashlib.sha256(data).hexdigest(),stats,[]
    with zipfile.ZipFile(io.BytesIO(data)) as z:
        for member in z.infolist():
            if not member.filename.lower().endswith('.txt'):continue
            for line in z.read(member).decode('latin1').splitlines():
                if not line.strip() or line.lstrip().startswith('#'):continue
                stats['input']+=1
                parts=[x.strip() for x in line.split(',')]
                try:
                    d=datetime.datetime.strptime(parts[0],'%d/%m/%Y %H:%M:%S')
                except ValueError:
                    stats['malformed_time']+=1
                    continue
                if d.year!=2015 or (d.month,d.day) in [(3,29),(10,25)]:
                    stats['date']+=1
                    continue
                if d.minute%5 or d.second:
                    stats['offgrid']+=1
                    continue
                key=d.strftime('%Y%m%d%H%M')
                if key in rows:
                    rows[key]='duplicate'
                    stats['extra_copy']+=1
                    continue
                try:
                    values=[int(round(float(x)*100)) for x in parts[1:4]]
                    if len(values)!=3:raise ValueError
                    assert all(abs(float(x)*100-v)<1e-7 for x,v in zip(parts[1:4],values))
                    rows[key]=values
                except (ValueError,OverflowError):
                    rows[key]='invalid'
    selected=[]
    for stamp,value in sorted(rows.items()):
        if isinstance(value,str):stats[value]+=1
        else:
            selected.append([site,stamp,*value])
            stats['kept']+=1
    assert 2*stats['input']==sum(stats.values())
    return site,info['url'],hashlib.sha256(data).hexdigest(),stats,selected

if __name__=='__main__':
    sources=sorted([r for r in json.loads(get(meta))['result']['resources'] if r['name'].endswith('2015.zip')],key=lambda v:v['name'])
    assert len(sources)==14
    headers='bad_archive input malformed_time date offgrid extra_copy duplicate invalid kept'.split()
    with concurrent.futures.ThreadPoolExecutor(3) as pool, open('sources.csv','w') as log, gzip.GzipFile('levels.csv.gz','wb',mtime=0) as raw:
        writer=csv.writer(log,lineterminator='\n')
        writer.writerow(['site','url','sha256',*headers])
        with io.TextIOWrapper(raw,encoding='utf8') as f:
            out=csv.writer(f,lineterminator='\n')
            out.writerow('site stamp Leq100 L10_100 L95_100'.split())
            for site,url,sha,stats,rows in pool.map(extract,sources):
                print(site,len(rows),flush=True)
                writer.writerow([site,url,sha,*[stats[k] for k in headers]])
                out.writerows(rows)
