from reportlab.pdfgen import canvas
from reportlab.lib.colors import HexColor
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.platypus import Paragraph
from reportlab.lib.styles import ParagraphStyle
from pathlib import Path
from datetime import datetime, timezone
import csv, os
from ah1_verify import PIN
for name,base in [('Body','DejaVuSans'),('Bold','DejaVuSans-Bold'),('Serif','DejaVuSerif'),('SB','DejaVuSerif-Bold')]:
    pdfmetrics.registerFont(TTFont(name,'/usr/share/fonts/truetype/dejavu/'+base+'.ttf'))
pdfmetrics.registerFontFamily('Body',normal='Body',bold='Bold',italic='Body',boldItalic='Bold')
pdfmetrics.registerFontFamily('Serif',normal='Serif',bold='SB',italic='Serif',boldItalic='SB')
# Pin metadata to the revision date for deterministic document builds.
os.environ["SOURCE_DATE_EPOCH"] = str(int(datetime(2026,12,30,0,0,0,tzinfo=timezone.utc).timestamp()))
c=canvas.Canvas('AH1_proof.pdf',pagesize=(612,792),invariant=1)
c.setTitle('Greedy cuts for alternating forward extrema | AH1 independent investigation')
ink='#102B40'; teal='#006D69'; muted='#485F70'; wash='#E9F5F2'; rule='#C9D8DC'; gold='#A54E27'
def txt(x,y,t,f='Body',s=10,col=ink,align='left'):
    c.setFillColor(HexColor(col)); c.setFont(f,s)
    {'left':c.drawString,'right':c.drawRightString,'center':c.drawCentredString}[align](x,y,t)
def line(x,y,X,Y,col=rule,lw=.6):
    c.setStrokeColor(HexColor(col)); c.setLineWidth(lw); c.line(x,y,X,Y)
def rect(x,y,w,h,col):
    c.setFillColor(HexColor(col)); c.rect(x,y,w,h,fill=1,stroke=0)
def start(n,cat,title):
    global y
    global current
    current=n
    if n>1:
        assert y >= 50, (current,y)
        c.showPage()
    txt(46,752,'AH1     /     INDEPENDENT INVESTIGATION', 'Bold',9,teal)
    txt(566,752,'30 DEC 2026     •     '+cat,'Bold',8.5,muted,'right')
    line(46,741,566,741,teal,1.3)
    txt(46,706,title,'SB',21)
    line(46,45,566,45)
    txt(46,28,'JaredVogler2 / Agent_discovery     •     Registration 69539c7838','Body',8.2,muted)
    txt(566,28,f'{n}   /   5','Bold',8.5,muted,'right')
    y=687
def par(t,sz=10.05,ld=14.5,after=7,col=ink,x=46,w=520,font='Body'):
    global y
    if current in (2,3) and sz==10.05: sz,ld,after=9.6,13.3,5
    t=t.replace('ᵦ₊₁','<sub>b+1</sub>').replace('ᵦ₋₁','<sub>b−1</sub>').replace('ᵦ','<sub>b</sub>')
    ob=Paragraph(t,ParagraphStyle('p',fontName=font,fontSize=sz,leading=ld,textColor=HexColor(col)))
    h=ob.wrap(w,1000)[1];y-=h;ob.drawOn(c,x,y);y-=after
def head(t):
    global y
    y-=16;txt(46,y,t,'Bold',12,teal);y-=8
def eq(t):
    global y
    rect(46,y-26,520,26,wash);y-=5
    par(t,11,15,0,x=56,w=500,font='Serif')
    y-=13
def table(widths,rows,rh=21):
    global y
    rh=19
    assert sum(widths)==520
    for j,row in enumerate(rows):
        y-=rh
        if j==0 or j%2:rect(46,y,520,rh,ink if j==0 else '#EFF4F6')
        x=46
        for i,(v,w) in enumerate(zip(row,widths)):
            txt(x+7 if i==0 else x+w-8,y+rh/2-3.3,v,'Bold' if not j else 'Body',9.1,'#FFFFFF' if not j else ink,'left' if i==0 else 'right')
            x+=w
    line(46,y,566,y);y-=8
def plot():
    global y
    row=next(r for r in csv.DictReader(open('results/witnesses.csv')) if r['station']=='USM00072357' and r['date']=='2026-01-09' and r['setting']=='primary')
    T=[int(v)/6600 for v in row['temperature_numerators_centi_C'].split()]
    assert row['cuts_index0']=='28 43 53' and len(T)==65
    x=lambda i: 82+7.32*i
    z=lambda t:y-28+(t+10)*1.25
    txt(46,y-10,'Norman, Oklahoma    /    9 January 2026    /    one admissible profile','Bold',9,ink)
    for v in [-20,-40,-60,-80]:
        line(82,z(v),551,z(v));txt(74,z(v)-3,str(v),'Body',8,muted,'right')
    txt(47,y-28,'°C','Bold',8,muted)
    for i in range(0,65,8):
        txt(x(i),y-131,str(6+i//4),'Body',8,muted,'center')
    for i in range(64): line(x(i),z(T[i]),x(i+1),z(T[i+1]),teal,1.35)
    for i,label in [(28,'P   13.00'),(43,'R   16.75'),(53,'P   19.25')]:
        line(x(i),y-41,x(i),z(T[i]),gold,.8)
        c.setFillColor(HexColor(gold));c.circle(x(i),z(T[i]),3.1,fill=1,stroke=0)
        txt(x(i),y-36,label,'Bold',8.5,gold,'center')
    txt(315,y-145,'Grid height (km)','Body',8,muted,'center')
    y-=152
start(1,'RESULT','Greedy cuts for alternating extrema')
par('<b>The conjecture holds.</b> Every returned cut is an upper bound on the corresponding first hit. A single feasible profile attains them all. If a stage has no cut, that same construction avoids the stage through the search horizon. The decisive step is to start each new stage at its upper envelope.',11.1,16,7,font='Serif')
head('The registered question')
par('AH1 scans for a first tropopause candidate P, a restart R and a second P at strictly increasing indices. The series are T + 2z for P and −T − 3z for R, with height z in km. P compares the current value with all eight following values using ≤. R compares with all four using &lt;. Only indices 0 through 56 of the 65-point grid are searched.')
par('Under primary uncertainty, 24 of 169 feasible field profiles force this sequence. For each of those 24, every fixed triple fails on some completion. A forced sequence can therefore have uncertain locations even though all three latest locations are jointly attainable.')
plot()
par('This example reaches all three latest indices (28, 43, 53). At the last cut the running upper minimum is −4346 and the next eight lower values have minimum −4297, in centi-degree units with the constant height offset removed. One step earlier, −4346 exceeds −4385, so the cut fails there.',9.2,13,6,muted)
head('The general statement')
par('Take a feasible chain of n real variables T with closed interval bounds, finite closed adjacent increment bounds and finite tight envelopes. At each stage let xᵢ = sTᵢ + cᵢ with sign s = ±1, reversing sign between stages. Offsets may change by stage and site. The allowed transformed steps [−dᵢ, uᵢ] before applying boxes have dᵢ, uᵢ &gt; 0. Use a fixed positive width w per stage and complete windows through horizon H. A hit means xᵢ ≤ all of the next w values, or &lt; all for a strict stage.')
par('Let L and U be tight lower and upper envelopes of x over the original feasible set. From start a through H compute')
eq('Mᵢ = min { Uₖ ∣ a ≤ k ≤ i }     &nbsp; &nbsp; &nbsp;   Fᵢ = min { Lⱼ ∣ i &lt; j ≤ i + w }')
par('Take the first b with Mᵦ ≤ Fᵦ for a weak stage, or Mᵦ &lt; Fᵦ for a strict one. Restart at b + 1. Stop at the first failure. The returned prefix is exactly the prefix forced on every profile. No statement about earliest indices or endpoint-only windows is needed.')
start(2,'PROOF','Why the stages join')
par('<b>Envelope fact.</b> Coordinatewise minima and maxima preserve every box and every inequality xⱼ ≤ xᵢ + C. Compactness and finite aggregation give feasible profiles L and U. On a chain a forward interval projection and backward intersection give these tight bounds. All steps below use the current stage’s coordinates.')
head('1    A cut is a universal deadline')
par('On any profile pick the <b>rightmost</b> actual minimum on [a,b]. Its value is at most Mᵦ. Later sites up to b are strictly higher, and those beyond b in its window have value at least Fᵦ. Hence this site qualifies, including for the strict rule. If a previous stage hit earlier, the current search begins no later than a and still hits by b. Induction gives all deadlines.')
head('2    Construct a feasible delaying profile')
par('For a strict test set δ = 0. For a weak test take the minimum of 1, all dᵢ and Mᵢ − Fᵢ over failed cuts scanned before success or exhaustion. Divide by n + 1 to get δ &gt; 0. In integer units δ = 1/(n + 1). Start at the upper envelope and use')
eq('vₐ = Uₐ,       vᵢ = min(Uᵢ, vᵢ₋₁ − δ)    for i &gt; a,       xᵢ = max(Lᵢ, vᵢ).')
par('The auxiliary v stays below U and never increases. Both choices for vᵢ are at least vᵢ₋₁ − dᵢ₋₁, since U satisfies that edge. Taking the maximum with L preserves the edge constraints and restores the boxes. In particular Mᵢ − nδ ≤ vᵢ ≤ Mᵢ. Construct through b, or to the end of the chain if there is no cut.')
head('3    Exclude earlier hits, including overlapping windows')
par('When the failed window at i stays within the constructed part, take j with Lⱼ = Fᵢ. For weak tests Lⱼ &lt; Mᵢ − nδ ≤ vᵢ and vⱼ &lt; vᵢ. For strict tests Lⱼ ≤ Mᵢ = vᵢ and vⱼ ≤ vᵢ. Hence xⱼ &lt; xᵢ or xⱼ ≤ xᵢ respectively. This also proves avoidance when no cut exists.')
par('For a window reaching b, use j = b. If b &gt; a then Lᵦ &lt; Mᵦ₋₁ in the weak case and Lᵦ ≤ Mᵦ₋₁ in the strict case. Otherwise Uᵦ ≥ Lᵦ gives Mᵦ = Mᵦ₋₁, and the cut at b together with Lᵦ would already force a cut at b − 1. Then Lᵦ ≤ Mᵦ ≤ Fᵦ, so Fᵦ₋₁ = Lᵦ. The failed margin at b − 1 therefore suffices for b to defeat every earlier test reaching it, since Mᵢ ≥ Mᵦ₋₁. No later changes can undo these failures.')
head('4    Join at the next site')
par('That same inequality gives Lᵦ ≤ Mᵦ, also immediate if b = a. Thus xᵦ ≤ Mᵦ and b qualifies under any feasible continuation. Choose xᵦ₊₁ = Lᵦ₊₁. The joining edge obeys')
eq('0 ≤ Lᵦ₊₁ − xᵦ ≤ Lᵦ₊₁ − Lᵦ ≤ uᵦ.')
par('The first inequality follows from the cut. The middle one uses xᵦ ≥ Lᵦ, and the last uses feasibility of L. As the next coordinate is −x plus a known offset, its upper envelope at b + 1 corresponds to precisely this T value. Repeat. After the last cut follow L, or after a failed stage use its complete avoiding suffix. An initial a &gt; 0 can be reached along U. This proves simultaneous attainment.  ■')
start(3,'VALIDATION','Independent exact checks')
par('A separate Z3 model over real numbers challenged each prediction. Exact rational witnesses were checked directly against the original boxes, step bounds and ordered scan.')
head('Full-window archive')
par('The two stations supplied 180 scheduled soundings. Four lacked bracketing, leaving 176 field profiles per setting. The table excludes synthetic data. “Fixed” counts forced cases with at least one triple of sites valid for every feasible completion.')
table([157,80,70,70,83,60],[['Retention','Infeasible','Feasible','Forced','Not forced','Fixed'],
['Alternate, ±0.10 K','7','169','24','145','0'],['All, ±0.10 K','43','133','109','24','106'],
['Every fourth, ±0.10 K','0','176','1','175','0'],['Alternate, exact','7','169','27','142','0'],
['Field total','57','647','161','486','106']])
par('The synthetic positive forced all four settings. Its primary latest P, R, P heights were 10.75, 13.25 and 16.75 km. With these controls the total was <b>651 feasible rows, 165 forced and 486 not forced</b>. Both archived latest P heights matched for all 165, giving 330 endpoint comparisons. Repeated settings use the same data.')
par('For a fixed site and a later j, the largest attainable difference xᵢ − xⱼ equals min(Uᵢ − Lⱼ, Σd) over the intervening edges. Start at Uᵢ and descend at the maximum rate clipped below by L. Both terms bound the difference, and L’s edge bounds give equality. Since Σd &gt; 0, a site is universal exactly when Uᵢ ≤ Fᵢ (strict &lt; for R). Scanning those sites independently reproduced the fixed-triple flags.')
head('Challenges to the proposed deadlines')
par('For each stage r and site i the oracle tracks whether stage r has occurred by i. It either occurred by i − 1 or the preceding stage was complete by i − 1 and the original inequalities at i hold. The initial empty stage is complete. All predicates use the same real T variables. No envelope values or constructed profile enter these constraints.')
par('<b>Query 1.</b> Can any proposed deadline be missed, including a missing hit? Always unsatisfiable. <b>Query 2.</b> Can one profile hit all proposed indices exactly and omit the first uncut stage, if any? Always satisfiable on feasible inputs. For infeasible archive rows, Z3 checked the raw bounds alone. ')
table([172,76,86,98,88],[['Design','Cases','All forced','≥3 cuts','Mismatch'],['Seeded random','1,500','85','210','0'],['Small factorial grid','3,888','135','135','0'],['Feasible archive','651','165','165','0']])
par('NumPy seed 68014 generated chains of length 8–18 with heterogeneous boxes, asymmetric edge capacities, 3–6 alternating stages, varying offsets, widths 1–4 and both tie rules. In 1,064 random cases a missing stage followed a successful one. The small grid crosses 3⁵ binary-endpoint boxes, 2³ tie patterns and two width patterns, with continuous real variables and unit step caps.',9.4,13.3,3,muted)
start(4,'INTERNAL REVIEW','Which prefixes can be kept?')
par('<b>Any prefix that delays the current stage to its cut can be kept.</b> Assume that some completion avoids a hit before b, starting at a. The rightmost minimum on [a,b] must be b itself, since it qualifies by the deadline argument. In the weak case any earlier tie for that minimum would also qualify. In the strict case a tie fails against b.',10.8,15.5,7,font='Serif')
par('Consequently b defeats each earlier window reaching it. Windows ending before b are fixed. The cut value is at most Mᵦ, so the joining inequality on page 2 applies to every such prefix. Replacing the suffix preserves previous stages if they too attained their own cuts. Arbitrary earlier decisions need not survive.')
head('A counterexample that separates the two claims')
par('Drop alternation. Test T twice, weak then strict, with windows of two, start 0, final candidate 3 and unit step caps. Use boxes {0}, [−1,1], [0,2], {1}, {2}, {2}. Each deadline is individually attainable. Their combination is impossible.')
table([170,190,160],[['First-hit pair','Example profile','Attainability'],['(0, 3)','(0, 1, 1, 1, 2, 2)','Possible'],['(1, 2)','(0, −1, 0, 1, 2, 2)','Possible'],['(1, 3)','Greedy prediction','Impossible']])
par('To delay the first hit to 1 requires T₁ &lt; 0 because T₂ ≥ 0. The step cap then forces T₂ &lt; 1. Since T₃ = 1 and T₄ = 2, site 2 must be the next hit.')
head('Independent search for counterexamples')
par('A separate AI reviewer encoded the continuous problem using exact bounds on pairwise differences. The program split each window by its first failed comparison or a hit, projected out scanned variables and recovered rational profiles. It compared the cut vector with the separate maxima and checked that the full vector occurred as a single outcome.')
table([209,98,117,96],[['Family','Cases','Hit tuples','Discrepancies'],['Six-site factorial','46,656','117,089','0'],['Seeded irregular chains','4,000','119,088','0']])
par('The counts sum attainable hit tuples per case. In 21,335 cases a missing stage followed a cut with candidates remaining. A second check on the same cases verified the restart edge for all feasible cut values after local failures across 82,977 cut stages. Only the specified six-site family was exhaustive.')
head('A limitation of using only tight intervals')
par('Removing the edge constraints after tightening the boxes preserves the deadlines, since the same envelopes give the same cuts. It may change whether a pattern is possible. For boxes {2}, [1,2], [0,1], {0}, the width-one sequence weak T, strict −T, weak T requires (2,2,0,0). Its middle step violates a unit cap even though each value belongs to its tight box.')
start(5,'SCOPE & SOURCES','What could be publishable?')
par('<b>Position this as a candidate methods note.</b> The strongest contribution is the explicit construction attaining all latest hits on one slope-constrained profile. Related results make priority uncertain. The internal AI review does not establish external acceptance or atmospheric prevalence.',10.9,15.6,6,font='Serif')
head('Two boundaries of the proof')
par('<b>Repeat the sign.</b> Take the four boxes {0}, [−1,1], [0,2], {1} with unit step caps. Search two weak forward minima with w = 1 and H = 2. The first cut is 1, and the second search finds none since U₂ = 2 &gt; L₃ = 1. Yet if T₁ ≥ 0, site 0 hits and a second hit must follow, because avoiding both requires T₁ &gt; T₂ &gt; 1. If T₁ &lt; 0, site 1 hits and T₂ ≤ T₁ + 1 &lt; 1 forces site 2. The latest pair is (1,2), for example on (0, −1, 0, 1). The high start at site 2 needed to avoid that hit cannot follow a delayed first hit.')
par('<b>Remove downward motion.</b> Two [0,1] boxes with increment in [0,1] always give a weak hit at index 0 for w = 1. The cut fails because U₀ = 1 &gt; L₁ = 0. Both controls were checked by the real solver. These examples refute unrestricted extensions. They do not prove every hypothesis is necessary.')
head('How the result differs from prior work')
par('<b>Villaverde and Kreinovich (1993)</b> already use running extrema to locate alternating extrema under interval error. Their proof even assembles one continuous function with chosen extrema. For w = 1, avoiding a strict minimum means maintaining a nonincreasing sequence, directly linking AH1 to their monotonicity test. Greedy alternation and joining alone have clear precedents. [1]')
par('<b>Driemel et al. (2013)</b> give the same boundary comparison for imprecise minima [5, Lemma 10]. Join suffix indices at distances 1 to w. The neighbors outside a prefix are exactly its next w sites. This yields the strict single-stage rule for independent boxes. A small increasing tilt handles weak ties. Meyer’s graph flooding [6] also explains much of the single-stage construction.')
par('The question for external review is whether the signed restart and simultaneous deadlines add enough beyond those methods. References [2–4] cover related extrema and difference constraints. The AH1 scan uses linear arithmetic work for fixed widths and stage count. A separate existence test is needed to distinguish impossible and ambiguous cases.')
head('Sources and provenance   /   clickable')
base='https://github.com/JaredVogler2/Agent_discovery/blob/'+PIN+'/projects/AH1/'
def link(url,t): return '<link href="'+url+'" color="#006D69"><u>'+t+'</u></link>'
for s in [
    '[1] Villaverde &amp; Kreinovich. '+link('https://www.reliable-computing.org/archive/reliable-computing-journal/1993/interval-computations-1993-4-pp-176-194.pdf','A Linear-Time Algorithm That Locates Local Extrema…')+' Interval Computations 4 (1993), 176–194. See especially pp. 183–191.',
    '[2] Villaverde &amp; Kreinovich. '+link('https://www.cs.utep.edu/vladik/2012/tr12-05.pdf','Locating Local Extrema under Interval Uncertainty. Multi-D Case')+' (2012).',
    '[3] Berry et al. '+link('https://doi.org/10.1007/s00285-020-01471-4','Using extremal events to characterize noisy time series')+'. J. Math. Biol. 80 (2020), 1523–1557.',
    '[4] Dechter, Meiri &amp; Pearl. '+link('https://doi.org/10.1016/0004-3702(91)90006-6','Temporal constraint networks')+'. Artificial Intelligence 49 (1991), 61–95.',
    '[5] Driemel et al. '+link('https://doi.org/10.20382/jocg.v4i1a3','Flow computations on imprecise terrains')+'. JoCG 4 (2013), 38–78. Definition 6 and Lemma 10.',
    '[6] Meyer. '+link('https://arxiv.org/abs/1305.5756','Flooding edge or node weighted graphs')+'. arXiv 1305.5756 (2013).',
    'AH1   /   '+'   •   '.join(link(base+p,p) for p in ['blocks-plan.md','protocol.md','profiles.csv','results.csv','independent.csv'])+'. See the '+link('https://github.com/JaredVogler2/Agent_discovery/blob/main/projects/AH1/review.md','review record')+' for code, scope and comparisons.']:
    par(s,8.25,11.5,3,muted)
assert y >= 50, (current,y)
c.save()
