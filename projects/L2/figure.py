"""Draw the registered follow-up obstruction."""
out=['<svg xmlns="http://www.w3.org/2000/svg" width="856" height="462" viewBox="0 0 856 462">',
     '<rect width="856" height="462" fill="white"/>',
     '<defs><marker id="a" markerWidth="7" markerHeight="7" refX="6" refY="3" orient="auto"><path d="M0,0 L6,3 L0,6 Z" fill="#07665c"/></marker></defs>',
     '<g fill="#193951" font-family="DejaVu Sans,sans-serif" text-anchor="middle">']
def label(x,y,t,size=16,bold=400):
    out.append(f'<text x="{x}" y="{y}" font-size="{size}" font-weight="{bold}">{t}</text>')
label(428,33,'One missing edge defeats a prescribed descent',24,700)
label(428,63,'Numbers are heights. Shaded vertices are fixed. Every edge allows a difference of at most one.',15)
for k,values in enumerate([[1,2,1,1,1,1,0,1,1],[2,2,2,0,1,1,0,0,0]]):
    center=214+428*k
    label(center,111,['A feasible surface','A locally feasible route'][k],20,700)
    xy=[(center+100*(i%3-1),162+100*(i//3)) for i in range(9)]
    route=[0,1,2,5,8,7,6,3]
    for i,(x,y) in enumerate(xy):
        for j,(u,v) in enumerate(xy):
            if i<j and abs(x-u)+abs(y-v)==100:
                bad=k and (i,j)==(0,3)
                stroke='#c5422c' if bad else '#bcccd4'
                style='stroke-width="5" stroke-dasharray="8 4"' if bad else 'stroke-width="2"'
                out.append(f'<path d="M{x},{y} L{u},{v}" stroke="{stroke}" {style}/>')
    if k:
        for i,j in zip(route,route[1:]):
            x,y=xy[i]
            u,v=xy[j]
            out.append(f'<path d="M{x},{y} L{u+0.27*(x-u)},{v+0.27*(y-v)}" stroke="#07665c" stroke-width="4" marker-end="url(#a)"/>')
    for i,(x,y) in enumerate(xy):
        color='#f6d48e' if i in [1,6] else '#f5f9fb'
        out.append(f'<circle cx="{x}" cy="{y}" r="23" stroke="#193951" stroke-width="2" fill="{color}"/>')
        label(x,y+7,values[i],21,700)
    label(center,421,['All twelve edges satisfy the cap.','The red edge has a forced difference of two.'][k],15)
    label(center,444,['The first step to the right rises.','The arrows permit no rise.'][k],15)
out.append('</g></svg>')
open('figure.svg','w').write('\n'.join(out)+'\n')
