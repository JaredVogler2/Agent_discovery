import csv
def series(path,fields,eyes=False):
    with open(path) as f:
        return {float(z['s']):[float(z[k]) for k in fields.split()]
                for z in csv.DictReader(f) if z.get('mm','0')=='0' and
                (not eyes or float(z['d'])==.50)}
cuts=series('meters.csv','c1 c2 c3')
eyes=series('eyes.csv','V_low O_low V_high O_high',True)
test=series('independent.csv','z1 z2 z3 V30 O30 V65 O65')
assert len(test)==7 and test.keys()==cuts.keys()==eyes.keys()
for s in test:
    deviations=[abs(x-y) for x,y in zip(cuts[s]+eyes[s],test[s],strict=True)]
    print(s,max(deviations[:3]),max(deviations[3:]))
    assert max(deviations)<1e-7
