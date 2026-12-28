"""Synthetic integer inputs for finite square tests."""
import csv
def save(name,header,rows):
    with open(name+'.csv','w') as f:
        w=csv.writer(f,lineterminator='\n')
        w.writerow(header.split())
        w.writerows(rows)

def pairs():
    p=q=1
    while True:
        yield p,q
        if q>=10**6:break
        p,q=p+2*q,p+q

exponents=(3,6,9,12,15)
if __name__=='__main__':
    save('inputs','p q',pairs())
    save('grid','x8 y8',[(x,y) for x in range(-24,25) for y in range(-24,25)])
