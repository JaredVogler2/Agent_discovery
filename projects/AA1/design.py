"""No random inputs. Store rational target speeds and alternative exponents."""
import csv
from fractions import Fraction as F

def save(file,keys,rows):
    with open(file+'.csv','w') as f:
        w=csv.writer(f,lineterminator='\n')
        w.writerow(keys.split())
        w.writerows(rows)

sets={'fixed':[F(1,8),F(5,16),F(3,4),F(1)],
      'even':[F(1,8)+F(7*i,24) for i in range(4)],
      'grid':[F(1,8)+F(j,256) for j in range(225)]}
powers=[1000+s*k for s in (-1,1) for k in range(1,51)]

if __name__=='__main__':
    save('targets','design index x',[(key,i,x) for key,xs in sets.items() for i,x in enumerate(xs)])
    save('exponents','n_times_1000',[(n,) for n in powers])
