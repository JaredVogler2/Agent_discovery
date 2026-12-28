"""Check certified blend intervals with Python integers and no optimizer."""
import csv
from decimal import Decimal
from fractions import Fraction
import gzip

U = 10**8
P = 30*U
T = 25600
W = 10**11
SCALE = 10*W*P*T
BOUND = [(5,15),(-3,3),(-1,1),(0,15),(0,40)]  # in tenths
L = ['Diopside','Actinolite']


def raw(s):
    v = Decimal(s)*U
    assert int(v)==v and 0<=v<=2*U
    return int(v)*30


def arrays(x,j):
    # A entries use denominator P. Last inequality enforces h<=gain.
    A = []
    for side in (1,-1):
        for i in range(61):
            k = 6+5*i
            if j==12:
                p = (min if side==1 else max)(x[k-6:k+7])
                diff = 0
            else:
                p = x[k+j-6]
                diff = x[k+j-5]-p
            A.append([side*p,side*P,side*(i-30)*U,side*diff,-P])
    return A+[[-P,0,0,P,0]]


def lower(A, rhs, pars):
    # y has denominator PT, weights and coefficients use W.
    coeff = [0,0,0,0,W*P]
    base = 0
    assert len(pars)>=4 and len(pars)%2==0
    for row,z in zip(pars[4::2],pars[5::2]):
        assert z<=0 and 0<=row<len(A)
        base += z*rhs[row]
        for k in range(5):
            coeff[k] -= z*A[row][k]
    return 10*base + T*sum(min(c*l,c*u) for c,(l,u) in zip(coeff,BOUND))


def upper(A, rhs, pars):
    a,b,c,h = [max(l*W//10,min(v,u*W//10)) for v,(l,u) in zip(pars[:4],BOUND)]
    h = min(h,a)
    err = max([0]+[T*(a*x+b*y+c*z+h*d)-W*r
                   for (x,y,z,d,_),r in zip(A[:-1],rhs)])
    assert 10*err <= 4*SCALE
    return 10*err


def main():
    v = {}
    for filename in ['reflectance.csv','transfer-reflectance.csv']:
        with open(filename) as f:
            rows = csv.reader(f)
            next(rows)
            for role,label,_,*x in rows:
                v[role,label] = list(map(raw,x))
    v['mix','Neutral'] = [P//2]*313
    host = v['query','Diopside']
    mats = {(k,j):arrays(v['template',k],j) for k in L for j in range(13)}
    proofs = {}
    with gzip.open('supports.gz','rt') as f:
        for row in f:
            name,t,k,j,*pars = row.split()
            proofs[name,int(t),k,int(j)] = list(map(int,pars))
    last = {}
    totals = {}
    with open('spans.csv') as f:
        for row in csv.DictReader(f):
            name = row['contaminant']
            a,b = [round(Fraction(row[k])*T) for k in ('left','right')]
            assert a==last.get(name,0) and a<b<=10240
            last[name] = b
            y = [[(T-t)*host[i]+t*v['mix',name][i] for i in range(6,307,5)] for t in [a,b]]
            rhs = [r+[-s for s in r]+[0] for r in y]
            low, high = {}, {}
            for k in L:
                for j in range(13):
                    mat = mats[k,j]
                    pars = [proofs[name,t,k,j] for t in (a,b)]
                    low[k,j] = max(min(lower(mat,r,p) for r in rhs) for p in pars)
                    high[k,j] = max(upper(mat,r,p) for r,p in zip(rhs,pars))
                    assert low[k,j]<=high[k,j]
                for d in (low,high):
                    d[k] = min(d[k,j] for j in range(12))
            d,e = L
            eps = SCALE//10**6
            assert SCALE%10**6==0
            tag = row['reversing']
            if tag=='yes':
                assert low[e]-high[d]>eps and low[d,12]-high[e,12]>eps
            elif tag=='no':
                assert high[e]-low[d]<=eps or high[d,12]-low[e,12]<=eps
            else:
                assert tag=='unknown'
            sums = totals.setdefault(name,[0,0])
            sums[0] += (b-a)*(tag=='yes')
            sums[1] += (b-a)*(tag!='no')
    assert len(last)==8 and set(last.values())=={10240}
    print('name,lower_numerator,upper_numerator,denominator')
    for name,(a,b) in totals.items():
        assert (b-a)*2000<=T
        print(name,a,b,T,sep=',')


if __name__ == '__main__':
    main()
