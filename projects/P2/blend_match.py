"""Compare 246 grid checks to independent channel games."""
import csv
with open('blend_game.csv') as f:
    check={(r['class'],int(r['percent'])):(float(r['shared_margin']),float(r['independent_margin'])) for r in csv.DictReader(f)}
assert len(check)==246
errors=[]
with open('grid.csv') as f:
    for r in csv.DictReader(f):
        key=(r['contaminant'],round(100*float(r['alpha'])))
        if key not in check:continue
        a,b=check.pop(key)
        assert int(r['reversal'])==int(a>1e-6 and b< -1e-6)
        for label,value in [('shared',a),('independent',b)]:
            errors.append(abs(float(r[label+'_A'])-float(r[label+'_D'])-value))
assert not check and max(errors)<1e-7
print('maximum margin error',max(errors))
