"""Synthetic equal-area geometries and outward normal directions."""
import csv,itertools
with open('shapes.csv','w') as f:
    writer=csv.writer(f,lineterminator='\n')
    writer.writerow(['id','n','n2abs','phase_deg'])
    writer.writerow([0,2,0,0])
    for i,p in enumerate(itertools.product((2,3,4),(.4,.8),(30,60,90)),1):
        writer.writerow([i,*p])
