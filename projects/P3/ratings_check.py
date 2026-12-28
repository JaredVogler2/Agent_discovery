from cut import bounds,F
from collections import Counter
import csv
groups=Counter()
with open('ratings.csv') as f:
    for row in csv.DictReader(f):
        A,D,B,C,R,E=[F(row[k]) for k in 'ADBCRE']
        M=max(B,C,R)
        assert 0<M<=A
        for g in (10,8,6):
            args=A,D,A*g/10,M,C,R,E
            a,b=bounds(*args,0)
            c,d=bounds(*args,M/(2*A))
            assert a<=c<=d==b
            for key,flag in zip(['records','positive','gap20','half_gap20'],[1,b>0,b>0 and 5*a<=4*b,b>0 and 5*c<=4*b]):
                groups[(row['year'],row['coupling'],g,key)]+=flag
for group in sorted({k[:3] for k in groups}):
    print(*group,*(groups[group+(k,)] for k in ['records','positive','gap20','half_gap20']))
