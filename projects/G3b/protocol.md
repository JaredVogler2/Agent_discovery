# G3b • Largest empty interval under complete cyclic pair data

2026-12-28 UTC. Algebra and prior-art screening only. No patterns generated yet.

For a nonempty proper set A in Z/N let C_A(t) count ordered pairs of occupied sites at cyclic lag t. Equality at every t is homometry and forces the same k=C_A(0). Let g be the largest clockwise distance between successive sites, using N for a singleton. The largest empty run is g−1. Require all such distances at least h, the hard-core separation. Optimize the nonnegative difference D in largest gaps between two homometric sets. Normalize by N, independent of the distinction between gap and empty run. Rotations and reflections preserve all statistics and do not count as new witnesses.

## Predictions from exploration

1. For all N, D/N<1/2. At N=2hk (half the maximum packing count) define

       L = h max_{1≤r≤k} [k+1−r−ceil(k/r)]
       U = max_{1≤r≤k} [h(k+1−r)−ceil(hk/r)].

   Predict L≤max D≤U. At h=1 or k a perfect square the bounds coincide. The upper argument uses only lags through 2h−1, via counts of short neighbor gaps. The lower construction uses the known complementary-pair theorem on length 2k then dilates by h. A heuristic that only the largest run varies freely at fixed k,h would allow its whole spread without pair constraints. Require a case of strict improvement over that baseline.
2. Stronger **conjecture under test**, distinct from the claimed bound. Every tested half-packing class has maximum D=L, including nonlattice patterns. Archive the first strict counterexample if found. No extrapolation from a finite test.
3. At fixed h there should be homometric examples with D/N approaching 1/2, neither direct complements nor sets supported on proper sublattices. For k=s² on a circle of 2k cells, alternate s occupied runs of length s with empty runs of lengths k−s+1,1,...,1. Compare with the cell complement. Replace each occupied cell in each pattern with a common two-point motif at offsets 0,h in a cell of width 2h+1. Predict separation ≥h, full support in the sense gcd(N, all occupied-site differences)=1, and D/N=(s−1)²/(2s²). This is a construction using known homometry operations, not a claim of inventing those operations.

## Exact checks

- Exhaust half-packing designs N=2hk with h=1,k=2..10, h=2,k=2..9, h=3,k=2..8 and h=4,k=2..7. Enumerate gap compositions summing to N, retain one cyclic/reversed representative and group by the full directed difference histogram. Compare all class extrema to L and U, report orbit and signature counts, positive-range classes and maximizing representatives per design. Confirm the lower witness at every design directly. Compare to unconstrained spread (N−(k−1)h)−ceil(N/k).
- Independently check all nonempty proper binary sets on N=3..16 by bit rotation and population counts. Confirm the strict universal bound and reproduce the overlapping half-packing extrema. Include repeated, equally spaced and asymmetric patterns. Verify the bound with short-lag signatures alone on all main grid designs (checking U only at half packing).
- Evaluate the motif construction for h=1..5 and s=2..12 using direct integer correlation and gap measurements. Verify positive contrast excludes dihedral equivalence, gcd test and noncomplementary count. No data-dependent search for motif parameters.
- Any mismatch in an asserted bound, a construction or independent check rejects that corresponding assertion. Separate the stronger conjecture. Counts are combinatorial, without random inputs, measurement error, statistical testing or population claims. No experimental material or diffraction data used. Report proof limitations and uncertainty in priority.
