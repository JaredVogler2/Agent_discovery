"""Show the registered FIFO comparison's first counterexample, translated in time."""
import csv
with open('examples.csv') as f:
    example = next(row for row in csv.DictReader(f) if row['gap']=='0' and row['comparison']=='fifo_repeat')
assert (example['starts'],example['ends'],example['P'])==('000211','000112','2')
fixed = [[(3,4),(4,6)],[(3,5),(5,6)]]
stack = [[(3,4),(4,5),(5,6)],[(3,6)]]
with open('figure.svg','w') as f:
    def put(x): print(x,file=f)
    def text(x,y,s,size=16,color='#22394c',weight=400,align='start'):
        put(f'<text x="{x}" y="{y}" fill="{color}" font-size="{size}" font-weight="{weight}" text-anchor="{align}">{s}</text>')
    put('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 810 420" font-family="DejaVu Sans, sans-serif"><rect width="810" height="420" fill="#f7fafb"/>')
    text(20,35,'Two users, four stays, identical daily totals',23,weight=700)
    text(20,65,'Starts at times 3, 3, 4, 5. Ends at 4, 5, 6, 6. Immediate reuse allowed.')
    for t in range(3,7):
        x=164+150*(t-3)
        text(x,106,str(t),align='middle')
        put(f'<path d="M{x},114 V382" stroke="#c1ccd0" stroke-dasharray="5 4"/>')
    for j,blocks in enumerate([fixed,stack]):
        y=151+j*149
        text(20,y-17,['Oldest start first','Latest start first'][j],15,weight=700)
        for i,stays in enumerate(blocks):
            v=y+47*i
            text(20,v+23,['User A','User B'][i])
            for s,e in stays:
                x=164+150*(s-3)
                color=['#156174','#a54e17'][i]
                put(f'<rect fill="{color}" x="{x+2}" y="{v}" width="{150*(e-s)-4}" height="35" rx="4"/>')
                text(x+75*(e-s),v+24,f'[{s}, {e})',16,'white',500,'middle')
            text(634,v+23,str(len(stays))+(' stays' if len(stays)>1 else ' stay'))
        text(632,y-13,['2 repeat users','1 repeat user'][j],18,weight=700)
    put('</svg>')
