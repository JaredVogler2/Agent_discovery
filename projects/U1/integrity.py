"""Post-outcome identity check only. No new peak extraction or scoring."""
from prepare import loadmat,CACHE,hashlib,csv
from collections import defaultdict
seen=defaultdict(list)
for part in [0,1]:
    with open(f'runs{part}.csv') as f:
        for r in csv.DictReader(f):
            k=r['id']
            path=CACHE/f'{k}.mat'
            assert hashlib.sha256(path.read_bytes()).hexdigest()==r['sha256']
            mat=loadmat(path)
            for name,x in mat.items():
                if name.endswith('_DE_time') or name=='X217':
                    for j in range(x.shape[1]):
                        sha=hashlib.sha256(x[:,j].astype('<f8').tobytes()).hexdigest()
                        seen[sha].append((k,name,j,r['status'],len(x)))
                        if k in ('174','175','215','217'):
                            print(k,name,j,len(x),sha)
print('Groups with identical full arrays, including columns of X217')
for key,items in seen.items():
    if len(items)>1:
        print(key,items)
        assert sum(a[3]=='ok' for a in items)<=1
