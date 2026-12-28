# The sharp price of a sign certificate on unequal intervals

Lead extension after the initial application, [registered before numerical checks](gap-plan.md). In the [M4 model](protocol.md), if q symbols suffice with a gap promise, **5q** suffice to certify signs without the promise. Hence the additional fixed width is at most **three bits**. Both bounds are attained on the same 15-vertex graph.

## Upper bound

Use contiguous bins. Replacing each class by its interval hull preserves extreme differences. Take the leftmost unassigned value and assign everything through the end of a hull containing it. Repeat to exhaustion. No hull is used twice, and shrinking the classes preserves compatibility.

For a bin [a,b] with more than 2d elements, retain [a+d,b−d] as a single central piece. No neighbor domain contains a y in that piece. Otherwise fixing y and switching between a and b produces both promised signs with unchanged messages. Since each neighbor domain is an interval, it lies entirely on one side of the central piece, so comparisons involving that piece are safe.

Divide each remaining d-element end into at most two pieces of length at most ⌈d/2⌉. For original bins with at most 2d elements simply use at most four such short pieces. If two short pieces overlap, every difference has magnitude at most 2(⌈d/2⌉−1)<d. The decoder can abstain. On disjoint pieces the order is fixed. Thus at most five symbols replace each original symbol, and ⌈log₂(5q)⌉ ≤ ⌈log₂ q⌉+3.

## Why four symbols can fail

Set d=4. Connect each of three vertices with domains [i,20+i], i=0,1,2, to both hubs [−20,2] and [20,40]. For each of these five vertices attach two private leaves whose domains are the first four and last four integers of the parent. Call these groups its end bands. On every edge one direction of a difference of four or larger is impossible. One symbol suffices under promise.

Assume a certificate with at most four contiguous bins per vertex. At each long interval starting at l the bin containing l+10 cannot touch either band. A leaf could equal the touching value, creating a tie, or remain fixed while the parent moved to l+10, producing a difference of at least four. The same reasoning precludes a bin touching both bands. Thus at least one band stays unsplit.

If the left band at i stays unsplit, the left hub must separate i−1 and i. The pairs (i+3,i−1) and (i,i) would otherwise require a sign and allow a tie in one message pair. An unsplit right band similarly forces the right hub to separate 20+i and 21+i by comparing (17+i,21+i) with (20+i,20+i).

Choosing one unsplit band at each of the three vertices forces two different cuts inside one end band of the same hub. That hub needs three bins touching that band, one for the opposite band and another for l+10. This contradicts four bins. The upper construction gives five, so the costs are zero and three bits.

## Verification

Run `python3 -B gap_check.py` using Python 3.12. The [transcript](gap_check.txt) gives the six pair counts and all fifteen codebooks. For the negative check each four-value leaf can reveal its value fully. After eliminating parent partitions incompatible with their leaves, none of 1,023 hub partition pairs permitted all three neighbors. The investigator independently reviewed the argument. No such three-bit difference is asserted for the ice data.
