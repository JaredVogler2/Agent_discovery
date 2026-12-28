# Testing arbitrary cumulative-interval constraints

[Registered plan](boxes-protocol.md) • [Program](boxes.py) • [Results](boxes.txt)

At fixed sample size and total, associate each sorted sample with its vector of interior cumulative sums. If two samples satisfy a collection of interval constraints, the entire coordinatewise box between them satisfies the constraints. Conversely that tight box is itself a valid collection of constraints. Consequently two distinct numerators can be consecutive in some feasible class exactly when there is a realizing pair whose tight box contains no intermediate numerator. This checks all boxes without visiting every possible combination of rank limits.

On fresh totals 25–28 and sizes 3–8, recursion over lengths of positive suffixes generated 16,168 samples. Each recursion subtracts one from every positive element and removes leading zeros. The positive suffix length uniquely specifies this reduction, so reversing it enumerates without duplication. The numerator calculation uses (N−1)T minus twice the sum of the interior cumulative coordinates.

Of 8,280,362 pairs with different numerators, 6,541,924 could violate at least one proposed bound based on their width and the unrestricted support. For those pairs the code intersects rank-specific bit masks with the open interval in numerator order. Every critical box admitted an intermediate value. Direct scans of the first critical case for each size and total agreed with the masks. There were no violations. The check concerns the specified grid and supplements the proof. Rows and overlapping boxes are not independent statistical trials.

From the root with CPython 3.12.14 and no extra dependencies run `python3 projects/C1/boxes.py`. No observational data or seeds are used.
