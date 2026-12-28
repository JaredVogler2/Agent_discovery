# Independent checks

The lead used the registered design and development inputs before reading the development estimates. [Direct covariance products](lead.py) avoid the investigator’s QR scoring. The trace of the product of the two regression coefficient matrices is the sum of squared canonical correlations. The design uses complete blocks and full rank. Rank loss within a shorter lag window would require further review. The [development counts](lead-dev.txt) agree for the subspace score with and without removing a plane, including one false alarm in seven nominal blocks.

## Pair outliers

The [integer calculation](separation.py) uses the ratio of three-column to two-column Gram determinants. This is the squared length of the candidate difference perpendicular to the geographic columns on the surviving edges. The [results](separation.txt) give k, squared raw separation, squared projected separation, then both radii. Halving distances reproduces the investigator’s projected radii 0.524707, 0.404517 and 0.312966 minutes in the Euclidean norm for zero, one and two outliers.

In particular all separations remain positive after any four deletions. Five suffice to hide a single station by removing all its incident edges. Two competing explanations with k outliers each can discard up to 2k edges between them. On the remaining edges the triangle inequality excludes ambiguity strictly inside the half-distance. Conversely split the minimizing deletions equally between the explanations. Fill each deleted coordinate according to the explanation retaining it and use the midpoint between the two fitted vectors on common edges. This attains the boundary. The result assumes the remaining error is bounded in aggregate across pairs. It cannot distinguish a physical delay from a clock delay that produces the same data.

## Held-out nominal records with injected shifts

The [second calculation](lead-test.txt) reproduced recovery in 183 and 182 of 288 imposed changes using Raw and Plane, respectively. Both had five false alarms on 12 null inputs. Both qualified 175 of 300 cases, all correct. Qualification on these repeated shifts is strongly clustered by block, so the success count cannot be read as 175 independent trials. The synthetic gradient and filter comparisons use the investigator implementation.
