"""Example of the promised-gap and certificate rules on one edge."""
svg=['<svg xmlns="http://www.w3.org/2000/svg" width="940" height="572" viewBox="0 0 940 572">',
     '<rect width="940" height="572" fill="white"/>',
     '<g font-family="DejaVu Sans,sans-serif" fill="#173650" text-anchor="middle">']
def text(x,y,t,size=15,bold=400):
    svg.append(f'<text x="{x}" y="{y}" font-size="{size}" font-weight="{bold}">{t}</text>')
def rect(x,y,w,h,c,edge,sw=1):
    svg.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{c}" stroke="{edge}" stroke-width="{sw}"/>')
text(470,33,'One edge, twelve possible values and a gap of four',23,700)
text(470,64,'Each outlined rectangle is a pair of messages. Each small square is a pair of actual values.',15)
for k,origin in enumerate([92,548]):
    text(origin+150,108,['External gap promise','Honest certificate'][k],20,700)
    text(origin+150,134,['2 symbols per report · 1 bit','3 symbols per report · 2 bits'][k],16)
    A=([0,8,12] if not k else [0,4,8,12])
    B=([0,4,12] if not k else [0,4,8,12])
    for i in range(12):
        text(origin-20,180+25*i,i,13)
        text(origin+12.5+25*i,481,i,13)
        for j in range(12):
            color='#167568' if i-j>=4 else '#bd5527' if j-i>=4 else '#e7edf2'
            rect(origin+25*j,163+25*i,25,25,color,'white')
    for a,b in zip(A,A[1:]):
        for c,e in zip(B,B[1:]):
            rect(origin+25*c,163+25*a,25*(e-c),25*(b-a),'none','#173650',3)
    text(origin+150,504,'Second report',14,700)
    svg.append(f'<text transform="translate({origin-47},313) rotate(-90)" font-weight="700" font-size="14">First report</text>')
for x,c,t in [(78,'#167568','First larger by at least 4'),(380,'#bd5527','Second larger by at least 4'),(706,'#e7edf2','Gap below 4')]:
    rect(x,536,19,19,c,c)
    svg.append(f'<text x="{x+29}" y="551" text-anchor="start" font-size="15">{t}</text>')
svg.append('</g></svg>')
open('figure.svg','w').write('\n'.join(svg)+'\n')
