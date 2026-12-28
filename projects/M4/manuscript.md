# Fixed-width reports for comparing large changes on a graph

*Research note · 2026-12-28 · potential venue: IEEE Signal Processing Letters*

## Abstract

Suppose each date sends a short code for its own integer measurement and a decoder compares chosen pairs of dates. An external promise of a sufficiently large change permits the decoder to ignore small differences. An honest certificate must support every announced direction. On a common domain, promised comparisons reduce to assigning nonconsecutive boundaries with disjoint choices across edges. The cost of certification exceeds the promise optimum by at most one bit on common domains and by at most three bits on arbitrary intervals. Both bounds are sharp. An endpoint rounding argument gives an exact finite optimization for unequal domains. Of 480 settings constructed from public marginal ice extent ranges, 365 required fewer bits with the external promise. The budget excludes public metadata and codebook distribution. No assertion is made that actual changes satisfy the promise.

## 1. Question

[Functional scalar quantization](https://arxiv.org/abs/1206.1299) and [classification-aware quantization](https://doi.org/10.1109/JSAIT.2020.2986467) consider related design problems. Particularly close is [optimal two-encoder scalar quantization for linear classification](https://doi.org/10.1109/ISIT45174.2021.9518076), which gives a path algorithm for training error and interleaving for symmetric training sets. A single promised pair here can be expressed as zero classification error on all sufficiently separated inputs. We ask how much one common budget must provide when each report serves several comparisons and honest sign certification may be required.

Fix a finite simple graph G and nonempty finite integer intervals Xᵢ, one per vertex. Inputs range over their Cartesian product. A deterministic encoder at i sends one of at most q symbols as a function of its own value. The graph, intervals, encoders and integer threshold d ≥ 1 are public. An edge decoder sees only endpoint identities and their two symbols. The fixed width per report is ⌈log₂ q⌉ bits, permitting zero bits for a constant message.

- Under the **promise**, the decoder must report the sign of xᵢ−xⱼ if |xᵢ−xⱼ| ≥ d. Smaller changes impose no requirements. The promise concerns only the queried edge.
- Under the **certificate**, the same large-gap answers are required. On smaller changes the decoder may abstain or give a correct strict sign. Equal values require abstention.

Neither rule requires identifying whether the threshold is met. In particular a certificate of direction does not certify a minimum magnitude.

![Message rectangles for a sign comparison](figure.svg)

*Figure 1.* For d = 4 the upper right rectangle on the left includes (0,11) and (7,4). Reporting “second larger” is correct on the first and wrong on the second, which lies outside the promise. On the right, comparisons in the three diagonal blocks can be withheld. Every cross-block sign is correct.

## 2. Contiguous codes and common domains

Each symbol pair defines a rectangle of inputs. Let m and M be the minimum and maximum first-minus-second difference. Promise failure occurs precisely if m ≤ −d and M ≥ d. Certificate failure occurs if and only if m ≤ −d and M ≥ 0, or m ≤ 0 and M ≥ d.

**Lemma.** Contiguous symbol cells suffice for both rules on arbitrary interval domains.

**Proof.** Replace each nonempty fiber by its integer interval hull. This changes neither extreme in any rectangle. Hulls may overlap. At each vertex, start at the first uncovered value and assign the interval through the last value of a hull containing it. Continue to the right until all values are covered. A used hull cannot be needed again. Each resulting rectangle is contained in a compatible hull rectangle. ∎

Assume at least one edge and drop isolated vertices. Translate a common N-value domain to start at zero. Divide it into B = ⌈N/d⌉ consecutive blocks of d values, shortening the last if needed.

**Theorem 1.** Certification needs exactly B symbols. A promise budget q ≤ B suffices exactly when each vertex can select B−q of the B−1 interblock boundaries with no two consecutive at that vertex and disjoint selections across every edge.

**Proof.** Consider representatives 0,d,…,(B−1)d. Certification cannot merge any two at a vertex. A neighbor could report the smaller representative, creating a tie and a large gap under identical messages. Conversely aligned blocks suffice, with abstention on matching blocks.

Under the promise, representatives at least two blocks apart cannot share a symbol, since an intermediate neighbor value permits both large signs. Thus each symbol covers one representative or an adjacent pair among representatives it covers. At least B−q adjacent pairs merge. Their boundaries are nonconsecutive, and two neighbors merging the same boundary would allow both large signs by swapping representatives. Discard any excess selections.

Conversely merge full blocks at the selected boundaries. Each symbol spans one or two blocks. Two neighboring symbols share at most one block, since sharing two requires a common selected boundary. If both values lie in their common block the gap is small. Otherwise the block indices in the rectangle can differ in at most one direction. A promised comparison therefore has a valid decoder. ∎

The selection rule is a homomorphism into an [almost 2-stable Kneser graph](https://arxiv.org/abs/0912.4748), whose vertices are nonconsecutive subsets and edges mean disjointness. For B=5 and q=4 each vertex selects one of four boundaries. Feasibility is four-colorability, NP-complete by adjoining a universal vertex to a [three-coloring instance](https://doi.org/10.1016/0304-3975%2876%2990059-1). Membership for these fixed parameters follows by inspecting a coloring.

For a graph with clique and chromatic numbers both k ≥ 2, the optimum is B−⌊(B−1)/k⌋. The clique supplies the lower bound, and assigning boundaries cyclically among the k colors attains it. This covers complete graphs and nonempty bipartite graphs. Even one edge requires q ≥ ⌈(B+1)/2⌉, so certification costs at most one extra bit. Figure 1 attains it.

## 3. What changes on unequal domains?

**Theorem 2.** The certificate alphabet is at most five times the promise minimum. The largest possible fixed-width bit penalty is exactly three.

**Proof.** This [follow-up](gap-plan.md) was motivated by the unequal-range results below. Start with contiguous promise bins. For a bin longer than 2d, no neighboring domain can meet its middle after removing the first and last d points. A fixed neighbor there would allow both large signs. Keep that middle as one symbol. Divide each end into at most two intervals of length ≤⌈d/2⌉. Split shorter bins into at most four such intervals. Overlapping short intervals span at most 2⌈d/2⌉−1 ≤ d integer values, so allow abstention. Disjoint intervals have known order and the middle symbols can only meet disjoint opposing intervals. This uses at most five symbols per original symbol and at most three additional bits.

For sharpness use d=4. Each of [i,20+i] for i=0,1,2 compares with both hubs [−20,2] and [20,40]. Give every long domain two private leaf neighbors, its first and last four values. Zero bits suffice under the promise since each edge admits at most one large direction. Under certification, no symbol may cover both end bands, or an end value and the point ten above the domain minimum. A leaf can equal that end value, producing a tie and a large difference with the same messages. Thus four symbols allow at least one end band of each long domain to stay unsplit.

An unsplit left band [i,i+3] forces the left hub to separate i−1 from i, to distinguish a gap of four from equality. An unsplit right band similarly forces the right hub to separate 20+i from 21+i. Two of the three central domains must force different cuts on the same hub. These cuts fall within one four-value end band, using three symbols there in a contiguous partition. With the opposite band and interior the hub needs at least five symbols. The lemma rules out arbitrary four-symbol partitions too. ∎

See [the separate gap proof and checks](gap-bound.md). The three-bit example is a synthetic comparison graph.

## 4. Exact finite optimization

Write bins as half-open integer intervals [a,b) and [c,e). Compatibility means

**b−c ≤ r or e−a ≤ u**

for (r,u)=(d,d) under the promise and for both (d,0) and (0,d) under certification. This follows by substituting the extreme differences. For at most q symbols we can ask for exactly the smaller of q and the interval size at each vertex, because refinement is safe. This yields a system of disjunctions on integer cuts. Two implementations used half-open and inclusive endpoints. The [integer search](exact-plan.md) timed out on some instances, motivating a [finite reduction](lattice-plan.md).

**Theorem 3.** Collect residues modulo d of every public lower endpoint and one-past-upper endpoint. It suffices to place all internal cuts at integers with these residues.

**Proof.** Round a cut x down to the greatest permitted integer f(x) ≤ x. This fixes all public endpoints and is nondecreasing with f(x+d)=f(x)+d. If b ≤ c+r for r=0 or d then f(b) ≤ f(c)+r. Thus every satisfied disjunction stays satisfied. Remove zero-length bins created by rounding. The surviving bins still partition each domain, with no increase in alphabet size. ∎

Introduce a Boolean variable for each possible internal cut and allow at most q−1 per vertex. For adjacent vertices and candidate bin starts s,t require, whenever both opposing extremes are attainable inside the domains, a cut in the first domain in (s,t+r] or the second in (t,s+u]. More precisely skip the constraint if t+r exceeds the first domain maximum or s+u exceeds the second. If no such cut exists, the bins containing s,t extend at least to t+r and s+u respectively or already start farther right. Their extremes contradict compatibility. Conversely a failed rectangle supplies a failed clause by taking its actual starts. When one arm is empty, the nearest candidate t on that side suffices by inclusion. This reduces the exact problem to finite covering with cardinality constraints. The candidate count still grows with domain width divided by d.

## 5. Verification

The [registered primary study](protocol.md) examined all 64 labeled four-vertex graphs, common sizes N=1,…,6, d=1,…,N and q=1,…,N. We enumerated every partition up to symbol names and used exact search over compatible assignments, checking conflicts on actual value pairs. Both contracts agreed with the formulas and contiguous search in all 5,824 settings. The 1,125 ordered interval-pair and threshold settings in 0,…,4 gave identical minimum budgets with and without contiguity for both rules. An [independent reviewer](review.md) reproduced the counts by clique and coloring checks. Both later optimization approaches verified all 2,250 unequal-domain optima and the 516 positive predecessor budgets that should fail.

For the application we used only the [K2 ranges](../K2/levels.csv) derived from the [NOAA/NSIDC climate record](https://doi.org/10.7265/b18j-z797), treating each square kilometer as an assignable unit. A date's marginal ice zone extent, defined by monthly concentrations 15–79%, can range from L to L+B under the published bracket counts. Here B denotes unresolved mass in K2. The four dates are the same month in 2006–09. Two hemispheres, four months and ten bracket widths give 80 panels. Each used thresholds 50,000, 100,000 and 250,000 km², comparing either successive years or every pair. The same underlying summaries recur across settings. No actual marginal count or observed sign enters the optimization.

The private baseline starts d-wide bins at each date's lower bound. These bins guarantee promised comparisons because two spans of at most d−1 cannot cover both signs with magnitudes at least d. Their shifts may invalidate certificates. The initial coordinated upper bounds used common aligned bins starting at the lowest public value, with cyclic merging for the promise. We compared them with lower bounds obtained by restricting each clique to its domain intersection.

These initial bit bounds coincided for 240 of 480 promised settings and 190 certificate settings. The finite search reduced the previous upper cost for 194 and 158 settings respectively. Both follow-up predictions of a strict improvement somewhere held.

| Comparisons | Gap (km²) | Private bits | Optimal promise bits | Optimal certificate bits | Settings with promise cheaper |
|---|---:|---:|---:|---:|---:|
| Successive | 50,000 | 335 | 221 | 291 | 70 |
| Successive | 100,000 | 255 | 160 | 228 | 68 |
| Successive | 250,000 | 150 | 91 | 152 | 61 |
| All pairs | 50,000 | 335 | 253 | 315 | 61 |
| All pairs | 100,000 | 255 | 188 | 247 | 57 |
| All pairs | 250,000 | 150 | 110 | 159 | 48 |

Bit columns sum the per-report fixed width across 80 settings in each row. The private baseline is a promise design. It passed the certificate check in just 52 of 480 settings. The optimal promise cost beat that baseline in 372 settings. Relative to the promise optimum, certification required one extra bit in 361 settings and two in four. All four two-bit cases had a zero-bit promise code. For example, in the northern November panel at bracket width 3 and d=50,000, the public ranges alone fix the direction of every large change between each pair, conditional on that pair meeting the promise. But the 2007 range overlaps the 2008 and 2009 ranges at opposite ends. An honest certificate must distinguish at least three 2007 values (1,785,752, 1,835,752 and 2,060,116 km²). The first two conflict at a possible 2008 value equal to the first. The last two conflict at a possible 2009 value equal to the last. Contiguity then requires three symbols. The [archived codebook](proofs.jsonl) at index 195 fits two bits.

The final search used 594 decisions outside the initial closed bounds. Direct checks validated 352 feasible codebooks. Of 242 rejections, 195 had a sequence of separated values forced into distinct symbols by fixed neighboring reports, 15 followed from counting available gaps on common arithmetic progressions, and 32 used two Boolean solvers with different cardinality encodings. Of these 32, 31 were additionally verified by both integer formulations. Row 460 at four promise bits relied on the two Boolean checks after the integer solvers timed out. Those solvers share a clause generator. A [separate subset test](README.md#independent-panel-460-check) subsequently confirmed this rejection with different clauses and MapleSAT, without relying on the rounding theorem. [Verification details and timeout history](README.md) distinguish this residual implementation risk from formal proof. All recorded non-timeout decisions agreed across methods.

## 6. Limits

This is a comparison of release designs for known integer ranges. The ranges use divisible area units and the published data mask. They do not model uncertain ice retrievals, preserve whole grid cells or represent a time series model. Codebooks depend on the allowed comparisons, public ranges and threshold. Reusing them under a different contract may fail. If the publisher cannot directly encode the marginal count or cannot rely on a separate source for the gap promise, the smaller promised budgets have limited operational relevance. The data do not establish any change in actual ice extent.

[Inputs and reproduction](README.md) · [Search log and references](sources.md) · [Gap theorem](gap-bound.md)
