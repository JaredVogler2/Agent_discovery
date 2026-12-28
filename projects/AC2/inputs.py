"""Ordered synthetic event list, before inference."""
import itertools,csv
events=list(itertools.product((-1,1),(-4,-2,0,2,4)))
with open('inputs.csv','w') as f:
    out=csv.writer(f,lineterminator='\n')
    out.writerow(('id','signs','contrasts'))
    i=0
    for n in range(1,5):
        for seq in itertools.product(events,repeat=n):
            i+=1
            out.writerow((i,*(' '.join(map(str,x)) for x in zip(*seq))))
