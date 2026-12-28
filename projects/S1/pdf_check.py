"""Check the alternate PDF presentation against extracted text rows."""
from extract import ROOT, YEARS, fetch
from pathlib import Path
import csv,hashlib,subprocess,sys,re


def main(cache):
    with open('pdf.csv','w',newline='') as out:
        dst=csv.writer(out)
        dst.writerow('release state url sha256 planted emerged'.split())
        for state,years in YEARS.items():
            with open(state+'.csv') as fp:
                expected={(r['release'],r['stage']):r['raw'].split(':')[1].split() for r in csv.DictReader(fp)}
            with open(state+'-sources.csv') as fp:
                dates=[r['release'] for r in csv.DictReader(fp)]
            for day in dates:
                raw=fetch(cache,day[:7]+'.html',ROOT+'/publication/crop-progress?date='+day[:7])
                paths=re.findall(r'href="([^"]+\.pdf)"[^>]*><span[^>]*><time datetime="'+day,raw.decode())
                assert len(paths)==1,(day,paths)
                url=ROOT+paths[0]
                data=fetch(cache,day+'.pdf',url)
                text=subprocess.check_output(['pdftotext','-layout','-','-'],input=data).decode()
                status=[]
                for name in ['Planted','Emerged']:
                    target=expected.get((day,name[0]))
                    table=re.search('Corn '+name+r'\s*[-–]\s*Selected States',text)
                    if table is None:
                        status.append('absent' if not target else 'missing')
                        continue
                    block=text[table.end():].split('\f')[0]
                    match=re.search(r'^\s*'+state+r'\b[^\n]*',block,re.M)
                    vals=match.group(0).strip().replace('–','-').split()[-4:] if match else []
                    status.append('ok' if target==vals else ' '.join(vals) or 'unreadable')
                dst.writerow([day,state,url,hashlib.sha256(data).hexdigest(),*status])
                out.flush()


if __name__=='__main__':
    main(Path(sys.argv[1]))
