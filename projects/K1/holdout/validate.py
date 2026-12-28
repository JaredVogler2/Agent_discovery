"""Use temporary combined inputs and leave the primary study unchanged."""
import csv,gzip,shutil,sys,subprocess
from pathlib import Path
from statistics import mean
from tempfile import TemporaryDirectory

with TemporaryDirectory() as work:
    tmp=Path(work)
    with gzip.open(tmp/'inputs.csv.gz','wt') as dest:
        for path in ('../inputs.csv.gz','inputs.csv.gz'):
            with gzip.open(path,'rt') as source:
                header=next(source)
                if path.startswith('..'):dest.write(header)
                for row in source:
                    if row.split(',')[6][:4] in ('2021','2022','2025'):
                        dest.write(row)
    shutil.copy('../retrieve.py',tmp)
    code=Path('../analyze.py').read_text()
    assert code.count('range(4),range(21)')==1
    code=code.replace('(4,3553,5)','(5,3553,5)').replace('range(4),range(21)','(0,1,4),range(21)')
    (tmp/'analyze.py').write_text(code)
    subprocess.run([sys.executable,'-B','analyze.py'],cwd=tmp,check=True)
    assert (tmp/'calibration.csv').read_bytes()==Path('../calibration.csv').read_bytes()
    for name in ['weeks','estimates','station','summary']:
        shutil.copy(tmp/(name+'.csv'),'.')
    shutil.copy('../review_check.py',tmp)
    sys.path.insert(0,work)
    import review_check as check
    panel=list(check.summaries(check.profiles(check.records(),2),.05,'wet'))
    with open('summary.csv') as f:
        primary=[r for r in csv.DictReader(f) if (r['depth'],r['floor'],r['label'])==('5-10','0.05','wet')]
    assert len(primary)==5
    for j,row in enumerate(primary):
        assert len(panel)==int(row['sites']) and sum(n for _,n,_ in panel)==int(row['weeks'])
        for i,key in enumerate(['MAE','correct','false_alarm','paired_MAE']):
            assert abs(mean(s[j][i] for _,_,s in panel)-float(row[key]))<1e-5
    for site,n,scores in panel:
        print('omit',site,'daily corrected minus joint',mean(s[3][0]-s[0][0] for other,_,s in panel if other!=site))
    print('eligible',len(panel)>=4)
