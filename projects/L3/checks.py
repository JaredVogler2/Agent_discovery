"""Deterministic unit tests for the exact arithmetic and event windows."""
from datetime import date
from analyze import calendar,thresholds,runs,measure,pattern,SCALE

assert list(runs([0]+[1]*5+[0]*2+[1]*5))==[(1,6),(8,13)]
assert list(runs([1]*4+[0]+[1]*4))==[]
base=[i for y in range(30) for i in range(365)]
# Ascending annual temperatures produce 11 repeats per year.
# Rank 296 is the last 26 and 297 the first 27.
v=[y for y in range(30) for i in range(365)]
assert thresholds(v,base,[0,365-1,None])==[261*62]*3
assert calendar(date(2020,2,29)) is None
assert calendar(date(2020,3,1))==59
assert calendar(date(2019,12,31))==364
times=range(24)
gaps=[[(9 if 5+i*2<=t<9+i*2 else -3)*SCALE for t in times] for i in range(6)]
sums=[sum(g)//SCALE for g in zip(*gaps)]
event,=measure(times,sums,[0]*24,gaps,0,'mean')
assert event[:9]==[7,16,10,0,0,1,1,1,1]
assert event[9]=='2:4:-2'
# Negative deviations everywhere can pass a deliberately low aggregate cutoff.
gaps=[[-SCALE]*24 for i in range(6)]
event,=measure(times,[-6]*24,[-7*SCALE if 9<=t<=13 else 0 for t in times],gaps,0,'mean')
assert event[:7]==[9,13,5,0,0,1,0]
# A five-day local run ending on the first aggregate day must exclude it.
gaps[0][5:10]=[SCALE]*5
event,=measure(times,[sum(g)//SCALE for g in zip(*gaps)],
               [-7*SCALE if 9<=t<=13 else 0 for t in times],gaps,0,'mean')
assert event[:7]==[9,13,5,0,1,0,0]
assert pattern([1,2,1],6)==(False,False,'')
print('classification checks passed')
