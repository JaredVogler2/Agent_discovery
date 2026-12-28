# Sharpening the schedule ratio

After the registered tests, the integer distance argument suggested a stronger prediction. No fresh computation with the following schedules before registration. Use the same pairs, slot units and contrast as [before](protocol.md). Let S=1/L and K=max S/min S over day permutations. Predict max S ∼ 2e m^m, min S → 2, hence K ∼ e m^m, where e here denotes Euler's number.

Serialize epochs for this construction as probe followed by m dominoes, each two consecutive days in some order. Domino 1 holds left reference and first path edge. Interior domino i holds spoke and outgoing path edge. Final domino holds both right edges.

* Even m=2h. Use probe m+1. Take index sequence 1,3,5,… through h's largest odd and then descending evens starting with the largest even ≤h, ending with 2 if available. For each j in sequence append (2j−1,2j) followed by (m+2j,m+2j+1).
* Odd m=2h+1. Use probe m. For j=h+1,h,…,1 append (m+2j,m+2j−1) and, only when j>1, (2j−3,2j−2).

Call this schedule D. Use the same index reflection as F→R to define D'. Predict D achieves max S asymptotically and D' achieves min S asymptotically. Seek a universal upper bound by pairing disjoint dates along a path and counting all edge weights. Check via exact weights, clock witnesses and calendar reversal m=2..32,64,128,256 and include m=512,1024 via weights and exact balance only. Check both against extrema previously found through m=4. A nonpermutation, failed bound or missing asymptotic proof rejects that part. No presumption of optimality at finite size.
