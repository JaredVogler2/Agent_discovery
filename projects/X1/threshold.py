"""Check the registered strict inequality for the one ambiguous panel."""
from fractions import Fraction
import csv
from integer_check import evaluate, U

def get(name):
    with open(name+'.csv') as f:
        row,=[r for r in csv.DictReader(f) if r['id']=='780']
    return row

case=get('cases')
prop=get('proposals')
d=int(prop['direction'])
low=int(Fraction(prop['ind'])*U)-1000
assert evaluate(case,d,0,'local') < -16
assert evaluate(case,d,low,'local') < -16
trial=low*14999999//10000000
assert trial*2 < low*3
score=evaluate(case,d,trial,'lower')
print('independent lower, trial (1e-13 degrees)',low,trial)
print('grid score minus error (1e-14)',score-16)
print('strict bound verified',score>16)
