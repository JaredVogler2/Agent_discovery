# Independent L1 assessment · 2026-12-28 UTC

I read only protocol.md and raw.csv.gz for this assessment. Run `python -B projects/L1/review_check.py` (Python 3.12, NumPy 2.3.5). I recomputed pooled ties as twice-centered ranks, tested the strictly increasing transform before sign reversal, and rescored every one-edge modification using indicator matrix products. Of 116 qualifying training edges the pruned component contains 20 vertices and 51 edges with distance three. A signed slip differs from null or its opposite on all incident edges. Different vertices of degrees d and e differ on at least d+e−2 edges, at least four here. A degree-three vertex realizes the minimum against null.

|Week|Joint clean|Joint robust|Local clean|Local robust|Incident matches / available|
|---|---:|---:|---:|---:|---:|
|July 8|38|38|38|38|180 / 180|
|Aug 5|40|40|40|40|202 / 204|
|Sep 2|40|40|40|40|196 / 200|
|Oct 7|40|40|40|40|202 / 204|
|Nov 4|38|34|38|26|164 / 164|
|Dec 2|40|40|40|40|204 / 204|
|Total / 240|236|232|236|224|1148 / 1156|

The pooled prediction holds. The entire robust advantage disappears if November is omitted. Both methods then reach 198/200. Joint leave-one-out totals range from 192 to 198 and local from 184 to 198. Joint null recovery fails in July and November, even though all available incident labels in slipped trials there match. Erasures can leave a null hypothesis indistinguishable from an unobserved slip. Local null recovery succeeds all six times. Invariance holds. At 100 MW rounding, joint clean and robust totals fall to 206 and 71, local to 174 and zero. Only 543 of 1,224 incident comparisons remain labeled with 535 matches. No joint null survives even clean in this sensitivity. Adequate coverage is a major condition, and clean null failure includes abstention.

For any competitor with loss gap g>0 from truth, a change can reduce the gap by at most two. There are at least g observed coordinates where only truth matches, enough to lose strict separation in ceil(g/2) substitutions to the competitor's labels. Minimize over competitors, allowing zero required changes if already tied or defeated. I computed the exact distance directly to each candidate's nonwinning region on graphs of 2–4 vertices. All 37,332 graph-observation-truth combinations agreed. All observed trial one-change tests agreed with a gap of at least three as criterion.

The sample is conditional on archived rows and reciprocal training agreement. I did not verify EIA extraction. No population estimate or operational fault attribution follows. The sign convention matters because the comparison uses the negative reciprocal flow after any transform. Substitution checks hold erasures fixed and do not simulate correlated failures.
