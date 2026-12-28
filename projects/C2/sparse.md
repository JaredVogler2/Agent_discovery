# Three services with two sparse lines

Lead [post-primary plan](sparse-plan.md). For pairwise coprime counts 2≤a<b<c with c≥ab let K(x,y)=min(x,y)(1−max(x,y)) and M maximize K(i/a,j/b) over 0≤i<a, 0≤j<b. The worst wait minus synchronized wait equals **60M/c² minutes**.

Fix the fast line at unit intervals on a circle of circumference c. Write P for the sum of squared gaps, so W=30P/c². Every maximizing schedule has a connected graph of lines joined by simultaneous departures. Otherwise shift one component without the fast line slightly in either direction. Gaps between components vary affinely with nonzero slope. Their squares sum to a strictly convex quadratic, precluding an interior maximum.

Inserting one departure at fraction x decreases P by 2h(x) for h(x)=x(1−x). Inserting two at x,y decreases P by 2[h(x)+h(y)−K(x,y)] by expansion. Each slow line contributes at most one per fast interval. For m trips the fractions are (j+r)/m for j=0,…,m−1 and 0≤r<1 by coprimality. Their h sum exceeds that at r=0 by h(r)/m. A fast-line tie is equivalent to r=0.

Directed slow-pair differences modulo c form ab points spaced c/(ab)≥1 since a,b are coprime. In synchronization the only slow coincidence is on a fast boundary and all interactions vanish. Thus half the increase in P equals the sum of interactions minus the two nonnegative fractional penalties.

**Both lines meet the fast line.** No penalty applies. One interaction contributes at most M. At most two are positive because their signed differences lie in (−1,1). If there are two, their absolute separations u≤v satisfy u+v≥1. Both coordinates are interior grid values so v≤1−1/a−1/b. At separation w the interaction is at most (1−w)²/4 by the arithmetic-geometric mean inequality. If u≤1/2 the sum is at most

    [(1−u)²+u²]/4 ≤ (1−u)/4 ≤ (1−1/a−1/b)/4 ≤ M.

The last inequality follows by choosing the grid points immediately below or at 1/2. If u>1/2 the sum is at most 1/8 and M≥1/6 since each lower midpoint is at least 1/3. Conversely place both maximizing fractions in the first fast interval. Each line visits zero fractional part somewhere and has no penalty. This achieves at least M and hence equality.

**Only one meets the fast line.** Connectivity forces the slow lines to tie. Their only positive interaction can be at that tie, by the spacing argument. Its common fraction x belongs to the grid of the first line. Let m denote the count of the other line and r the fractional part of mx. The net gain in P/2 is h(x)−r(1−r)/m. Replacing the second fraction by either enclosing grid endpoint reduces h(x)=K(x,x) by r(1−x)/m or (1−r)x/m. The smaller loss is at most r(1−r)/m, using the first when x≥r and the second otherwise. A grid endpoint of one gives zero interaction, equivalent to zero. Thus this case cannot exceed M either.

Since K≤1/4 the gain is at most 15/c². Taking consecutive a,b tending to infinity and c=ab+1 makes the normalized constant approach 15 by the midpoint bound.

## Check

Run `g++ -std=c++17 -O3 sparse.cpp -o /tmp/c2-sparse && /tmp/c2-sparse > sparse.txt`. The [300 checks](sparse.txt) list a,b,c, the enumerated increase in the sum of squared tick gaps, the prediction, the constructive increase, and rotation classes tested. All three increase columns agree. One fast interval contains ab ticks.
