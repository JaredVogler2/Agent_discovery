# Minimum species gains around a cycle from richness summaries alone

Research note • 28 December 2026 • authorship open

## Abstract

If taxon identities have been lost but seasonal counts and pooled richness remain, some compositional change can still be certified. We give an attainable lower bound for total gains along a fixed cycle of surveys. It is the largest of three quantities determined by increases in counts, the largest number absent at any one survey, and total absences. Two independent optimizations agree with the formula on all 25,849 tested summaries. Removing the closing comparison changes the optimum in 11,285 cases.

## Setting

Seasonal community studies [1,2] motivate comparisons across dates. The problem here concerns what remains inferable after aggregation. Graph bounds for unions [3] address related inequalities. Circular staffing models [4] also allocate labels across dates, often with prescribed schedules. Here union size and order are fixed and each species may occur in any nonempty subset of surveys. We minimize appearances after absence. Equivalent results in cyclic scheduling or finite event bounds remain possible.

Let n≥3 surveys have nonnegative integer sizes rᵢ with sum S and pooled size G, where max rᵢ≤G≤S. Each survey is a set Aᵢ. Take the last survey back to the first. A gain on edge i is a member of Aᵢ₊₁ absent from Aᵢ. Count repeated gains separately. Total gains T equal total losses by telescoping, so T is half the summed symmetric difference. No abundance or detection model enters.

## Theorem

Write V for the sum of positive size changes on all edges. Then

**min T = max{V, G−min rᵢ, ⌈(nG−S)/(n−1)⌉}.**

Every edge contributes at least its positive size change. Each species absent at least once must be gained at least once and contributes at most n−1 absences. The largest single-survey deficit and the rounded total deficit therefore supply the other bounds.

### Construction

Set p=min(min rᵢ, ⌊(S−G)/(n−1)⌋), K=G−p. Put p species everywhere. The residual sizes bᵢ=rᵢ−p lie between 0 and K and sum to at least K. If K=0 we are done. Otherwise on an edge from size u to v allow an integer gain between max(0,v−u) and min(v,K−u). The lower endpoints sum to V.

The upper endpoints sum to at least K. If all residual sizes are positive, the floor defining p gives sum bᵢ≤K+n−2. Removing the other n−2 positive sizes shows u+v≤K on every edge. Upper endpoints then sum to the residual total. This also works when some size is zero and all adjacent sums are at most K. Otherwise walk from a zero to the first edge with u+v>K. Previous upper endpoints sum to at least u by telescoping, and this edge supplies K−u.

If V≤K, choose gains within the intervals totaling K by increasing lower endpoints one unit at a time. Represent the first set by consecutive integer labels in a half-open interval of the required size, read modulo K. For gain g move the right endpoint forward by g and the left by u+g−v. The left endpoint advances between zero and u. The span from the old left to the new right is u+g≤K, so no unwanted identifications occur. Both endpoints advance exactly K around the cycle, and the newly added intervals cover every label.

If V>K, some residual size is zero. Otherwise V≤sum bᵢ−n<K. Start from zero and add labels only on rises, preferring never-used labels, and remove arbitrary labels on falls. The rises suffice to introduce all K labels, and closure at zero is automatic. This proves attainment.

### Figure 1. Why constant richness can conceal four gains

~~~text
Survey           1   2   3   4   back to 1
Species present  A   B   C   D       A
Size             1   1   1   1       1
~~~

With four species observed in four slots each must occur once. The three bounds are 0, 3 and 4. Comparing only neighboring sizes misses every gain.

## Methods and findings

After [registration](protocol.md), we enumerated multisets of G nonempty incidence histories for n=3 through 6 and G=0 through 4. Species names carry no information for the objective. We retained the minimum for each ordered size vector. Separately, a labeled dynamic program fixed the first subset and retained minimum cost given the current subset, accumulated union and size prefix. It added the closing cost at termination for the cyclic objective. We verified complete feasible coverage in both approaches. A separate [AI review](review.md) checked the construction and open-path result.

|n|Feasible summaries|Strict improvement over V|Smaller path minimum|
|---|---:|---:|---:|
|3|190|65|100|
|4|923|244|452|
|5|4,341|716|1,978|
|6|20,395|1,800|8,755|

The formula had zero error. Pooling strengthened V in 2,825 cases by as many as four gains. Without closure the sharp minimum is the larger of the positive path increments summed and G minus the first size, as proved in the review. The two optima may use different assignments. [Stratified results](results.txt).

## Interpretation and limitations

These are finite enumeration counts with no sampling uncertainty. They give no field prevalence estimate. In a linear time series, closure may create an artificial gain. Varying effort or imperfect detection can create apparent gains without ecological change. The theorem bounds changes in observed membership and permits arbitrary recurrence. The next empirical check is to remove identities from complete, seasonally replicated surveys and compare the certified minimum with actual gains while stratifying by effort.

## References and declarations

1. [Snake community study and seasonal comparisons](https://doi.org/10.7717/peerj.20025).
2. [Velvet ant community dynamics](https://doi.org/10.1371/journal.pone.0187142).
3. [Graph-based bounds on event unions](https://doi.org/10.37236/752).
4. [Scheduling a Full-Time Workforce to Meet Cyclic Staffing Requirements](https://doi.org/10.1287/mnsc.20.12.1561).

[Source screening and limits](notes.md). No field data used. AI agents developed the proof, software and draft. For consideration after human and priority review in *Ecological Informatics* or *Discrete Applied Mathematics*. Run `sh projects/D1/reproduce.sh` from the repository root. [Provenance](../../cycle2.md).
