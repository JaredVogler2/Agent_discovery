# When does the 20% gap persist up to nameplate?

A post hoc explanation of the [cap table](caps.csv), developed after the [sensitivity study](cap-plan.md). See the [extension plan](interval-plan.md). This result concerns the lossless, zero-floor model only. Divide power and energy by A, write g=G/A and let p be normalized generation in an hour. In these units C≤ρ.

**Claim.** Suppose some p>1. If min(1,p) averages strictly above 4/5 among hours with p>3/5, then the export caps g in [3/5,1] giving at least a 20% recovery gap form either the empty set or a closed interval ending at 1.

**Proof.** Write h and l for the high and low hourly charge terms in the [formula](protocol.md). Then h=min(C,(p−g)₊). In a subnameplate hour l=min(h,ρp). For p>1 we instead have l=min(C,ρ(p−1)+1−g). Let H and L sum the respective terms. Both outputs are truncated at the same positive B=min(E,12R,12g). Since H>0 throughout, the gap condition is equivalent to both L≤0.8 H and L≤0.8 B.

For g≥1−ρ, subnameplate hours have l=h since p−g≤ρp when p≤1. In an above-nameplate hour the two lines in 1−g have identical slopes, and h saturates no later than l. Thus as g decreases in this region, the increase in L is at least that in H. Also B cannot increase. Both inequalities persist when moving toward larger g.

For g≤1−ρ, above-nameplate hours have l=h=C. Otherwise l≥p h since h≤C≤ρ. Thus L/H is at least the h-weighted mean of min(1,p) on hours with p>g. The weights and values are ordered alike, so the weighted mean is at least the unweighted mean by the sum of pairwise products of differences. Restricting from p>3/5 to p>g can only raise that mean. This rules out a material gap here. Continuity gives the closed endpoint.

## Exact checks and a counterexample

Write p=df with d=D/A. For d>20/19 and each possible lowest active factor a, the active tail has f≥a. Its average increases weakly in d, so use the lower limiting d=max(20/19,0.6/a). Discard tails where a smaller factor is already active at that limit. The remaining lower bounds are 14/15, 23/25, 13/15 and 16/19. Every one of the 48 selected 2025 tight-coupling rows has d>20/19. The claim explains the shape of the 22 nonempty sets without predicting which sites have them.

For a different day take three hours at p=0.70, one at 1.01, all others zero. Set ρ=C=R=1/20, E=1/4 and use twelve night hours. At g=0.60 the outputs are 31/200 and 1/5. At 0.80 both give 1/20. At 1 they are 1/2000 and 1/100. Thus the gap criterion holds at both endpoints and fails inside.

Run `python3 -B interval.py > interval.txt` for the [rational calculations](interval.txt).
