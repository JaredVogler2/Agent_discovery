# Independent assessment • B1 • 2026-12-28 UTC

I received the hypothesis, encoding notes, protocol and raw CSV before seeing the team's conclusions or implementation. This was a separate AI review using the same model family. The observations are exact arithmetic on a specified model, with no sensor measurements. The hypothesis passes within its scope.

## Argument

Sum covariances over all circular positions for each fixed forward lag. Relative to white noise, lag zero changes by −G/2 because each replaced sample has variance 1/2. Lag one increases by G since each gap contributes two neighbor covariances of 1/2. Lag two increases by P/4 since each such pair shares one observed input. Other covariances vanish apart from the reverse lags. This uses the isolation rule. Independence is stronger than needed, since a common mean and identity covariance suffice.

Take m positive unit weights followed by m negative unit weights and zeros elsewhere. Their inner products with shifts by 0, 1, 2 are 2m, 2m−3, 2m−6 respectively for the specified sizes. Including the reverse shifts gives an energy change of −mG + 2(2m−3)G + (2m−6)P/2. Dividing by the complete 2mN proves the proposed correction. Masks 5 and 9 at N=17 have G=2 and differ by one pair. Their ratio differences (5 minus 9) are −1/68, 0 and +1/136 for m=2,3,4. Thus a gap count alone can miss even the sign of the pair contribution across scales.

## Checks and caveats

I separately enumerated integer masks and compared exact fractions. All 21,303 required keys are present once, with zero residual. The count-only maximum absolute ratio errors were 1/8 (9,226 rows), 0 (8,506) and 7/136 (3,571), in increasing m order. These maxima describe enumerated cases only. The file scales unnormalized **energies by 16**, consistent with multiplying amplitudes by four. This corrects an ambiguity in the accompanying verbal description.

I reconstructed the 48 additional cases by expanding the covariance of the two-window contrast. All filled and complete energies agree. The white circular expression fails for 14/16 nonwrapping cases, 16/16 circular positive MA cases and 16/16 circular negative MA cases, with maximum absolute errors 4/75, 19/234 and 19/66 respectively. The effects of boundaries and correlation are distinct. Even the nonwrapping test uses circular interpolation. No claim follows for typical instruments, random data-dependent losses, back-to-back gaps or the expectation of the square root of this statistic. Novelty needs separate assessment.

## Independent check code

Run from this directory with `sed -n '/^~~~python$/,/^~~~$/p' review.md | sed '1d;$d' | python3`.

~~~python
import csv,collections,itertools,fractions
F=fractions.Fraction
rows=[tuple(map(int,r)) for r in list(csv.reader(open('raw.csv')))[1:]]
want={(n,m,g,0,1) for n in range(9,18) for m in range(2,(n-1)//4+1) for g in range(2**n) if not g&(g<<1) and not (g&1 and g>>(n-1))}
allkeys={r[:5] for r in rows}
print(len(rows),len(allkeys),len(want),len(want-allkeys),len(allkeys-want))
d=collections.defaultdict(list); out=collections.defaultdict(list)
for n,m,g,a,w,y,x in rows:
 s={i for i in range(n) if (g>>i)&1}
 G=len(s); P=sum((i+2)%n in s for i in s)
 err=F(y-x,x)-F((3*m-6)*G+(m-3)*P,2*m*n)
 if n<24:
  assert not err and x==32*m*n
  d[m].append(abs(F((m-3)*P,2*m*n)))
 else:
  out[a,w].append(abs(err))
  def cov(i,j):
   return (4+a*a if i==j else 2*a if (i-j)%n in (1,n-1) else 0)
  def loc(i):
   return ((i-1)%n,(i+1)%n) if i in s else (i,i)
  def energy():
   return sum((1 if (i<m)==(j<m) else -1)*sum(cov(b,c) for b in loc((k+i)%n) for c in loc((k+j)%n)) for k in range(n if w else n-2*m+1) for i in range(2*m) for j in range(2*m))
  assert energy()==y
  s=set();assert energy()==x
print({k:(len(v),max(v)) for k,v in d.items()});print({k:(len(v),sum(bool(z) for z in v),max(v)) for k,v in out.items()})
~~~
