# Which repeated interruptions are possible in a ledger?

## Model and ordinary repetition

N≥1 accounts can receive C customer interruption records. There are no timestamps, account-specific duration caps or links between records. The labels are fixed to the records, independent of account assignment. Call an account a repeated case if it receives at least two qualifying records. For K qualifying records, the minimum number of repeated cases is 0 if K≤N and 1 otherwise, by spreading records first and then concentrating any excess. The maximum is min(N,⌊K/2⌋) by assigning pairs first. Nonqualifying records are irrelevant. In particular no duration statistic improves the minimum for ordinary repetition once C and a feasible ledger are given.

If each account instead has a cap of 12 total interruptions and C≤12N, at least max(0,⌈(C−N)/11⌉) accounts must repeat. Assign one record per account when possible, then fill the remaining capacity of each selected account before proceeding. This result concerns ordinary repetition only.

## Two reported exclusions

Represent two binary labels as rows and columns. Each record has duration 5+x minutes for some real x>0. It is long if x≥g=T−5>0. A margin gives count c and excess X=total minutes−5c. Require nonnegative integer counts, nonnegative excess, and the same grand totals on both axes. Positive excess and positive counts must coincide on each reported group.

No group can contain more than u(c,X)=min(c,X/g) long records. Let U be the smaller sum of u across the two axes. Then at most ⌊U⌋ records can be long. The corresponding account cap is min(N,⌊U/2⌋). Splitting never increases the pooled u, because the sum of minima cannot exceed the minimum of sums.

**Attainment within four records.** Suppose every positive one-way count is at least two. If C=0 there is nothing to prove. Remove inactive rows and columns. Reserve one undesignated record per cell. For each row let c' denote its count after reservation and give it integer designation capacity

    min(c', ceil(X/g)−1).

This is nonnegative and at most two below u. Do the same for columns. Take the smaller sum of capacities K, so K≥U−4. Allocate K designations separately to rows and columns within these capacities. Couple them by any nonnegative integer table with those margins, e.g. by greedily filling from the upper left. Couple all unused nonreserved counts similarly. Each designated record gets excess g. Every row and column still has strictly positive residual excess. Allocate that excess by the product of row and column residual amounts divided by their common total. Every cell receives a positive amount and contains at least one undesignated record. Distribute this amount equally over its undesignated records.

Thus a feasible table exists with at least K long records. Additional undesignated records may themselves be long. The account cap overstates the maximum by at most two. Under replication of a fixed ledger's reported margins by a common factor, the fractional loss vanishes. This proves a sharp population supremum. The argument also works for compatible real-valued population margins by reserving arbitrarily small positive masses in active cells. This construction does not require either label to contain the other.

## Exact finite solution by sweeping a single residue

This [follow-up](extension.md) also works with singleton rows or columns and identifies infeasible ledgers. A count table with total C, first row R and first column S has entries in row-major order

    n, R−n, S−n, C−R−S+n.

Similarly use the total excess and its margins, with intersection x real. Thus count and excess in each cell have the form b+s n and a+s x with common sign s=±1. The two tables must have identical positive support. This condition together with nonnegativity is sufficient because any positive excess can be divided among any positive number of records.

For one occupied cell with c records and excess y, the maximum number of long records is

    c                  if y≥c g,
    ceil(y/g)−1        otherwise.

In the second case some records must remain short and each requires strictly positive excess. Assign the displayed number excess g each, then divide the remainder equally among the others. The remainder is ≤g and if it equals g there are at least two others. Thus every short record gets excess in (0,g). In the first case equal allocation suffices. Empty cells contribute zero.

Write x=qg+r for integer q and 0≤r<g. In each cell put f=floor((a+s r)/g). The floor of y/g is then f+s q. Whether y/g is an integer depends only on r. Consequently each of the four residues (−s a) modulo g is a possible breakpoint. Include each distinct point and one midpoint of every intervening open interval, ending at g. Zero is a breakpoint. On each such piece f and integrality stay fixed, so all integer optimization decisions below are unchanged.

For a representative r, nonnegativity requires f+s q≥0 in each cell. These inequalities define an integer interval. Only its endpoints can give a zero cell, so split into singleton endpoints and strict interior. On each resulting interval the support is fixed. Enforce b+s n≥1 on that support and b+s n=0 elsewhere. This gives a second integer interval. Discard empty intervals.

Write d=n−q. All integer differences between the extreme possible values are feasible, since n and q range independently over integer intervals. The shortfall from c long records in each positive cell depends only on

    h=c−floor(y/g)=b−f+s d.

It is zero when h≤0 and h plus the indicator of integral y/g when h>0. Therefore total shortfall is affine between breakpoints h=0, with possible jumps at integer neighbors. Minimize by checking the feasible interval endpoints and the feasible values at and one unit either side of each breakpoint. Recover any q,n giving the chosen difference. Summing achieved marks and maximizing over the residue representatives gives the exact maximum. If no combination survives, no ledger is feasible.

There are at most eight residue representatives, three support intervals per representative, and fourteen candidate differences per interval. The number of arithmetic operations is bounded independently of ledger size for this two-by-two setting. Bit costs depend on input sizes. The [implementation](sharp.py) uses rational arithmetic.

## Verification

The [independent enumeration algorithm](oracle.py) loops over all feasible count tables and all possible designated counts within them. For each cell require y≥g times its designated count, strictly if any records remain undesignated, and y=0 if empty. These conditions are sufficient since remaining excess can be assigned to any records in the cell, giving priority to unmarked records if present. Each is an interval constraint on x. Integer margins and g in this test imply integer endpoints, so testing half-unit increments implicitly via doubled inequalities captures open endpoints exactly. The oracle seeks the **maximum** number that can be designated. Extra long records at a suboptimal designation cannot invalidate this maximum.

In [exact.csv](exact.csv) the two intersection values correspond to the group without MED and without loss of supply. The formulas above reconstruct cell counts, total excesses and an explicit allocation. Assign the resulting long records in pairs up to N. This yields a ledger, without a claim that the chosen durations can be scheduled physically within a calendar year.
