"""Show the pairwise tests and the one-season control using no plotting packages."""
import csv
print('<svg xmlns="http://www.w3.org/2000/svg" width="850" height="445" viewBox="0 0 850 445">')
print('<rect width="100%" height="100%" fill="#fafaf7"/><g font-family="sans-serif" fill="#142b3d">')
def text(x,y,s,size=15,color='#142b3d'):
    print(f'<text x="{x}" y="{y}" font-size="{size}" fill="{color}">{s}</text>')

text(26,34,'Can one planting-week-independent delay distribution fit both seasons?',21)
text(26,62,'At ±2 percentage points. Diagonal entries test each season separately.',15)
for panel,state in enumerate(('Iowa','Illinois')):
    x0=26+410*panel
    start=2018+4*panel
    text(x0,105,state,19)
    with open(state+'-scores.csv') as f:
        rows={(int(r['first']),int(r['second'])):r for r in csv.DictReader(f) if r['scenario']=='base'}
    for i in range(4):
        a=start+i
        text(x0,170+55*i,a)
        text(x0+82+75*i,128,a)
        for j in range(i,4):
            b=start+j
            x,y=x0+60+75*j,137+55*i
            r=rows[a,b]
            if int(r['Bminus']):
                color,label='#155e67','Fits'
            elif a!=b and (not int(rows[a,a]['Bminus']) or not int(rows[b,b]['Bminus'])):
                color,label='#83563d','Single'
            else:
                color,label='#af352b','Fails'
            print(f'<rect x="{x}" y="{y}" width="72" height="52" fill="{color}"/>')
            text(x+(14 if label=='Single' else 19),y+32,label,15,'#fff')
text(26,389,'Single = one season already fails by itself. In Illinois two pairs fail only when combined.')
text(26,417,'Every pair fits the reported whole percentages exactly when delay may depend on planting week.')
print('</g></svg>')
