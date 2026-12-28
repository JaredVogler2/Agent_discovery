"""Fixed original weights. Common-calendar lower limit and robustness."""
from math import sqrt, log
from analyze import read, C
for era in ['dev','hold','early']:
    if not read(era+'-chains'):
        r=read(era+'-units')[0]
        radius=C/sqrt(int(r['pairs']))
        print(era,'no eligible estimate; descriptive all-units only')
    else:
        r=read(era+'-results')[0]
        assert r['design']=='optimal' and r['outcome']=='cap30'
        radius=float(r['radius'])
    D=float(r.get('mean',r.get('cap30')))
    bias=float(r['bias'])
    lower=D-bias-radius
    print(era,'radius',radius,'lower',lower,'lower (alpha=.05/3)',D-bias-radius*sqrt(log(60)/log(40)))
    print('capped entries difference',D*30,'lower',lower*30,'proxy break even',(max(D-bias,0)/radius)**2)
