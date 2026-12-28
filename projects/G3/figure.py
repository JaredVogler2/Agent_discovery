"""Plot the held-out example from the two certified witness words."""
import csv
from pathlib import Path

with open("hinges.csv") as f:
    row=next(r for r in csv.DictReader(f) if (r["N"],r["M"],r["R"])==("20","10","4"))

svg=['<svg xmlns="http://www.w3.org/2000/svg" width="780" height="328" viewBox="0 0 780 328">',
     '<rect width="780" height="328" fill="white"/>',
     '<g font-family="DejaVu Sans, sans-serif" fill="#182e3d">']
def label(x,y,s,size=15):
    svg.append(f'<text x="{x}" y="{y}" font-size="{size}">{s}</text>')
label(24,31,"Four-position counts at fixed occupancy and run count",22)
for j,(key,color) in enumerate((("low","#106d79"),("high","#a74e24"))):
    x=24+380*j
    w=row[key]
    counts=[(w+w)[i:i+4].count("1") for i in range(20)]
    label(x,65,("Minimum" if not j else "Maximum")+f"    variance = {sum((c-2)**2 for c in counts)/20:g}")
    for i,v in enumerate(w):
        fill=color if v=="1" else "#e4ebee"
        svg.append(f'<rect x="{x+i*16}" y="78" width="14" height="14" fill="{fill}"/>')
    for i in range(5):
        t=counts.count(i)
        z=x+i*64
        svg.append(f'<rect x="{z}" y="{244-10*t}" width="42" height="{10*t}" fill="{color}"/>')
        label(z+13,238-10*t,t)
        label(z+16,265,i)
label(24,303,"Count per window (0–4). Bar labels give numbers of starts. Colored squares denote ones.",14)
svg.append("</g></svg>")
Path("figure.svg").write_text("\n".join(svg)+"\n")
