from panel import CASES,select,write,sys,F,Counter,gzip
from solver import solve
import json

def main(label):
    cases=select(label)
    stats=[]
    output=[]
    deleted=[]
    for sid,tests in cases.items():
        for k in CASES:
            try: summary,certificate=solve(tests[k])
            except Exception:
                print('ERROR',sid,k,flush=True)
                raise
            stats.append([sid,k,-1,*summary])
            output.append(dict(sid=sid,case=k,omit=-1,m=summary[0],**certificate))
    main=[r for r in stats if r[1]=='main']
    assert len(stats)==len(cases)*len(CASES)
    if main:
        sid=max(main,key=lambda r:r[9]-r[5])[0]
        x=cases[sid]['main']
        for i in range(len(x)):
            summary,cert=solve([*x[:i],(None,None),*x[i+1:]])
            deleted.append([sid,'main',i,*summary])
            output.append(dict(sid=sid,case='main',omit=i,m=summary[0],**cert))
    header='sid case omit m J T triple E_low E_high A_low A_high threshold material continuous'
    write(label+'_results',header,stats)
    write(label+'_delete',header,deleted)
    with open(label+'_certs.jsonl.gz','wb') as f:
        f.write(gzip.compress((''.join(json.dumps(z,separators=(',',':'))+'\n' for z in output)).encode(),mtime=0))
    for k in CASES:
        s=[r for r in stats if r[1]==k]
        if not s:continue
        print(k,'steps',Counter(r[3] for r in s))
        for j,flag in enumerate(header.split()[-3:],11):
            print(flag,Counter(r[j] for r in s),'retained',sum(r[j]==q[j]=='yes' for r,q in zip(s,main,strict=True)))
        for title,col in [('A',None),('A-T',5),('A-E',8)]:
            row=max(s,key=lambda r:r[9]-(r[col] if col else 0))
            print('largest lower',title,row[0],float(row[9]-(row[col] if col else 0)),
                  'upper across tracks',float(max(r[10]-(r[7 if col==8 else col] if col else 0) for r in s)))
    if deleted:
        print('omissions',deleted[0][0],len(deleted),'material',Counter(r[12] for r in deleted),
              'gap range',float(min(r[9]-r[5] for r in deleted)),float(max(r[10]-r[5] for r in deleted)))

if __name__=='__main__':main(sys.argv[1])
