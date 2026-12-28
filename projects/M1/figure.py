"""Three small graphs illustrating the quantifier change."""
out=['<svg xmlns="http://www.w3.org/2000/svg" width="1020" height="475" viewBox="0 0 1020 475">',
     '<rect width="1020" height="475" fill="white"/>',
     '<g font-family="DejaVu Sans,sans-serif" text-anchor="middle" fill="#18384b">']
def txt(x,y,s,size=15,w=400):
    out.append(f'<text x="{x}" y="{y}" font-size="{size}" font-weight="{w}">{s}</text>')
def link(a,b,color='#aabec7',width=3):
    out.append(f'<path d="M{a[0]} {a[1]} L{b[0]} {b[1]}" stroke="{color}" stroke-width="{width}"/>')
txt(510,36,'Two optional cells can force a destination together',25,700)
txt(510,65,'Start at the upper left. Move to equal or lower heights. Adjacent heights differ by at most two.',17)
for k,data in enumerate([[4,3,1,3,1,2],[4,3,1,5,3,2],[4,3,1,'x','y',2,3,2,2]]):
    mid=170+340*k
    txt(mid,111,['A   Reach the left cell','B   Reach the right cell','C   Add a third row'][k],18,700)
    pts=[(mid+(i%3-1)*102,162+i//3*91) for i in range(len(data))]
    for i,a in enumerate(pts):
        for j,b in enumerate(pts):
            if j==i+3 or (j==i+1 and j%3):link(a,b)
    indices=[[0,3],[0,1,4,5],[0,3,6,7,8,5]][k]
    for a,b in zip(indices,indices[1:]):link(pts[a],pts[b],'#087568',7)
    if k==2:
        for a,b in [(0,1),(1,4),(4,5)]:link(pts[a],pts[b],'#ac4b1c',7)
    for i,(x,y) in enumerate(pts):
        bg='#fbd598' if i==0 else '#e4eef4'
        if i in (3,5) and k<2:bg='#97d8c9' if i==[3,5][k] else 'white'
        if i==5 and k==2:bg='#97d8c9'
        out.append(f'<circle cx="{x}" cy="{y}" r="26" fill="{bg}" stroke="#18384b" stroke-width="2"/>')
        txt(x,y+7,data[i],20,700)
    if k<2:
        txt(mid,327,['x = 3,  y = 1','x = 5,  y = 3'][k],18,700)
        txt(mid,355,['Right cell avoided','Left cell avoided'][k])
    else:
        txt(mid,401,'Green works for x ≤ 4.')
        txt(mid,424,'Orange works for x > 4.')
txt(340,402,'Avoiding both requires x > 4 and y &lt; 2,',17,700)
txt(340,427,'which would break the cap between them.',17,700)
out.append('</g></svg>')
open('figure.svg','w').write('\n'.join(out)+'\n')
