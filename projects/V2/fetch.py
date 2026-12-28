"""Retrieve archive snapshots. Keep selected rows and source hashes."""
import calendar,concurrent.futures,csv,datetime,hashlib,html,io,re,subprocess

BL='https://www.bls.gov'
ERS='https://www.ers.usda.gov/media/'
sources=[ERS+'6456/consumer-price-index-cpi-forecasts-previously-published-estimates.csv?v=47891',
         ERS+'6464/historical-consumer-price-index-cpi-forecast-series.csv?v=58126']
cats=['All food','Food at home','Food away from home']
labels=['Food',*cats[1:]]

def get(url):
    data=subprocess.check_output(['curl','--retry','2','-fsSL','--max-time','35',url])
    return hashlib.sha256(data).hexdigest(),data.decode('utf-8-sig',errors='replace')

def forecasts():
    data=[]
    metadata=[]
    for regime,url in enumerate(sources):
        sha,content=get(url)
        metadata.append([regime,url,sha])
        for cat,m,y,t,key,value in list(csv.reader(io.StringIO(content)))[1:]:
            if y!=t or cat not in cats or not 2009<=int(y)<=2024 or int(m) not in (1,6,9,11):continue
            if (int(y)>2022)!=bool(regime):continue
            data.append([regime,y,m,cat,key,value])
    save('forecast_sources','regime url sha256',metadata)
    save('forecasts','regime year issue item statistic percentage',sorted(data))

def save(name,keys,rows):
    with open(name+'.csv','w') as f:
        w=csv.writer(f,lineterminator='\n')
        w.writerow(keys.split())
        w.writerows(rows)

def index():
    _,t=get(BL+'/bls/news-release/cpi.htm')
    links={}
    for path,date,mo,y in re.findall(r'href="(/news.release/archives/cpi_(\d{8})\.htm)">([A-Za-z]+) (\d{4}) Consumer Price Index',t):
        if 2008<=int(y)<=2024:
            key=int(y),list(calendar.month_name).index(mo)
            assert key not in links
            links[key]=[datetime.datetime.strptime(date,'%m%d%Y').date().isoformat(),BL+path]
    return [[y,m,*value] for (y,m),value in sorted(links.items())]

def release(meta):
    y,m,date,url=meta
    try:
        sha,t=get(url)
        text=html.unescape(re.sub(r'<[^>]*>',' ',t,flags=re.S))
        text=' '.join(text.split())
        tab=re.split(r'Table\s+1\.\s+Consumer Price Index for All Urban Consumers',text,flags=re.I)[-1][:30000]
        tab=' '.join(re.sub(r'\(\s*\d+\s*\)',' ',tab).split())
        assert 'Unadjusted' in tab[:1000]
        pairs=[]
        for label in labels:
            pattern=r'\b'+label+r'[. ]+([\d. ]+)'
            cand=[]
            for group in re.findall(pattern,tab,flags=re.I):
                vals=re.findall(r'\b\d{3}\.\d{3}\b',group)
                if len(vals) in (2,3):cand.append(vals)
            assert cand,(label,tab[:80])
            vals=cand[0]
            pairs.extend(vals[-2:])
        flag=bool(re.search(r'\b(corrected|correction)\b',text,re.I))
        return meta+[sha,int(flag),*pairs]
    except Exception as e:
        print('problem',y,m,type(e).__name__,str(e),flush=True)
        return meta+['']*8

if __name__=='__main__':
    forecasts()
    meta=index()
    print('archive links',len(meta),flush=True)
    with concurrent.futures.ThreadPoolExecutor(3) as pool:
        with open('prices.csv','w') as f:
            w=csv.writer(f,lineterminator='\n')
            w.writerow('year month released url sha256 correction_word prev_all all prev_home home prev_away away'.split())
            for row in pool.map(release,meta):
                w.writerow(row)
                f.flush()
