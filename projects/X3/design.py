"""Synthetic dimensionless inputs. Integer representation for exact coverage."""
from itertools import product
import csv

def families():
    return product((2,5),(1,2,8),((4,2),(6,2),(3,2),(2,1)),(0,1))

if __name__=='__main__':
    with open('grid.csv','w') as f:
        w=csv.writer(f,lineterminator='\n')
        w.writerow('K2_twice delta_fourfold S1_twice S2_twice capped first_D8 last_D8 first_h8 last_h8'.split())
        for b,c,(s,t),cap in families():
            w.writerow([b,c,s,t,cap,1,64,0,24])
