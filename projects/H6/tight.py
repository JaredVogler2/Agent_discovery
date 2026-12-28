"""Post-test solver sensitivity. Keep the registered default-optimizer checks unchanged."""
from functools import partial
from math import sqrt
import csv
import numpy as np
from inputs import F,ROOT,dates,save
import classcheck

def run():
    original=classcheck.linprog
    rows=[]
    classcheck.linprog=partial(original,options={'primal_feasibility_tolerance':1e-10,
                                               'dual_feasibility_tolerance':1e-10})
    try:
        with (ROOT/'corrected.csv').open() as fp:
            for rec in csv.DictReader(fp):
                q=F(rec['q'])
                x,t=(np.array(s,dtype=float) for s in dates(1,F(rec['H'])))
                pred=float(rec['predicted'])
                val,_=classcheck.challenge(x,t,float(q),(2-sqrt(1-3*q*q/4))/3)
                rows.append([rec['p'],q,val,pred-val])
    finally:
        classcheck.linprog=original
    save('tight.csv','p q LP error',rows)
    print('Max tightened discrepancy',max(abs(v) for *_,v in rows))

if __name__=='__main__':
    run()
