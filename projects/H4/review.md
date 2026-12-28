# H4 independent review · 2026-12-28 UTC

I read only protocol.md, population.csv, pairs.csv and simulation.csv before this assessment. The central identity follows directly by adding a uniform discrete shift J in {0,…,k−1} independent of the long measurement. Conditional on integer y, floor((y+J)/k) rounds y/k with the prescribed weights, also for negative y by Euclidean division. But

    floor((floor(U+Z_L)+J)/k) = floor((U+J)/k + Z_L/k).

The variable (U+J)/k is uniform and independent of Z_L. Thus scaling equality of the unrounded marginals suffices. No coupling of lagged increments or Markov property is needed. Taking conditional second moments and zero mass gives D and F, assuming finite second moments for D. For symmetric Gaussian variables coupled using the same standard normal deviate, the mean squared rounded value conditional on magnitude is the piecewise linear interpolant of integer squares, strictly increasing for nonnegative magnitude. The corresponding zero probability is the positive part of one minus magnitude. It is strictly decreasing on (0,1), an interval with positive probability under either positive scale. Hence the predicted signs hold for the stated alternatives.

A common phase is relevant for paired sampling and counterexamples. The marginal identity alone also holds under separate independent uniform phases. Independent additive frame errors give correlated displacement errors if the reference error is shared. Their **marginal** Gaussian variance increment is correct when both frame errors are independent of latent motion. The new reference phase remains uniform conditional on the errors by translation modulo one. Simultaneous Hoeffding widths use only independence across tracks and a union bound over six cells.

## Reproduction

Run this Python 3 standard-library check from projects/H4. I evaluated both Gaussian histograms via finite differences of the positive-part expectation, using symmetry for numerical stability. Center starts use normal interval probabilities. The check reconstructs paired F from the count table without generating trajectories.

```python
import csv,math
from collections import Counter,defaultdict
from itertools import product
from fractions import Fraction as Q

def tail(z):
    return math.erfc(z/math.sqrt(2))/2

def law(sd,phase):
    def payoff(j):
        z = j/sd
        return sd*math.exp(-z*z/2)/math.sqrt(2*math.pi)-j*tail(z)
    m = math.ceil(sd*14)+2
    if phase=='center':
        return {i:tail((abs(i)-.5)/sd)-tail((abs(i)+.5)/sd)
                for i in range(-m,m+1)}
    return {i:payoff(abs(i)-1)-2*payoff(abs(i))+payoff(abs(i)+1)
            for i in range(-m,m+1)}

def ms(d):
    return math.fsum(i*i*p for i,p in d.items())

population = {}
error = []
with open('population.csv') as f:
    for row in csv.DictReader(f):
        s,k,h,phase = float(row['sigma']),int(row['k']),float(row['H']),row['phase']
        noise = .125 if phase=='frame-error' else 0
        a = law(math.sqrt(s*s+noise),phase)
        b = law(math.sqrt(s*s*k**(4*h)+noise),phase)
        c = Counter()
        for i,p in b.items():
            for j in range(k):
                c[(i+j)//k] += p/k
        tv = sum(abs(a.get(i,0)-c[i]) for i in set(a)|set(c))/2
        d = k*k*(ms(a)-ms(c))
        f0 = a[0]-c[0]
        raw = k*k*ms(a)-ms(b)
        fields = ['TV','D','F','raw','uniform_error','apparent_short','apparent_long']
        calc = [tv,d,f0,raw,raw-(k*k-1)/6,ms(a)/2,ms(b)/(2*k*k)]
        error.extend(abs(float(row[key])-v) for key,v in zip(fields,calc))
        if phase=='uniform' and h==.5:
            assert max(tv,abs(d),abs(f0)) < 1e-8
        if phase=='uniform' and h!=.5:
            assert d*(.5-h)>0 and f0*(.5-h)<0
        if k==2 and phase=='uniform':
            population[s,h] = f0
assert len(error)==280 and max(error)<1e-8
print('largest population discrepancy',max(error))
totals, contrast = Counter(),Counter()
with open('pairs.csv') as f:
    for row in csv.DictReader(f):
        key = float(row['sigma']),float(row['H'])
        a,b,n = (int(row[t]) for t in ['short','long','tracks'])
        totals[key]+=n
        contrast[key]+=n*(2*(a==0)-max(0,2-abs(b)))
assert len(totals)==6 and set(totals.values())=={200000}
radius = math.sqrt(2*math.log(1200)/200000)
with open('simulation.csv') as f:
    for row in csv.DictReader(f):
        key = float(row['sigma']),float(row['H'])
        est = contrast[key]/(2*totals.pop(key))
        for field,v in zip(['F_hat','lower','upper','population_F'],
                           [est,est-radius,est+radius,population[key]]):
            assert abs(float(row[field])-v)<1e-10
        assert abs(est-population[key])<=radius
        if key[1]==.5:
            assert abs(est)<=radius
        else:
            assert abs(est)>radius and est*(key[1]-.5)>0
assert not totals

def joint(alternative):
    freq = Counter()
    for sign,u,b in product((-1,1),range(4),range(2)):
        short = sign*(2*b if alternative else 1)
        freq[(u+short)//4,(u+2*sign)//4] += Q(1,16)
    return freq
assert joint(False)==joint(True)
print('joint',joint(False))
```

All 280 population fields agreed within 1.14 × 10⁻¹³. All six simulated estimates and intervals matched the reported counts, and the alternative intervals excluded zero in the expected directions. The paired control produces mass 1/2 on (0,0), and 1/8 on each of (0,±1) and (±1,±1) with aligned signs. Latent mean-square ratios are 4 and 2. Thus even the recorded joint distribution is insufficient in general.

I did not independently regenerate the random streams or verify the random phase assumption in empirical tracking. Digitization that depends on brightness or position, localization noise, heterogeneous phase distributions and reused windows can all change interpretation. The simple discrete-shift construction suggests substantial overlap with classical stochastic rounding or dither theory. The application and limits merit further novelty review.
