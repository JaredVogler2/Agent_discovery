"""Registered panel cases in clockwise vertex order. Angles in degrees."""
import csv,itertools

with open('cases.csv','w',newline='') as dst:
    out=csv.writer(dst)
    out.writerow(['id','family','mode','epsilon',*[f'alpha{i}' for i in range(1,5)],*[f'beta{i}' for i in range(1,5)]])
    k=0
    for a,c,b,d,e in itertools.product([65,90,110],[65,90,110],[20,35,50],[20,35,50],[0,1,3,4]):
        out.writerow([k,'sharp' if e else 'control','SCSC',e,a,180-a,c,180-c,b-e,b+e,d-e,d+e])
        k+=1
    for j in range(7):
        e=4*2.**(-j)
        out.writerow([k,'lower','CCSS',e,*([90]*4),90-3*e,35,90-5*e,35])
        k+=1
    for mode in sorted(set(itertools.permutations('CCSS'))):
        for beta in itertools.product([20,35,50],repeat=4):
            out.writerow([k,'mixed',''.join(mode),'',72,96,88,104,*beta])
            k+=1
