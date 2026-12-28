# Independent review of shared-stop waiting

With earlier phases fixed, rotations preserving them are multiples of the least common multiple of their periods. Each new phase needs only residues below the gcd of its period and that accumulated step. A connected tie graph is necessary at any real maximum by [strict convexity](sparse.md). Following a spanning tree gives integer phase differences.

The lead used the protocol before viewing investigator outputs. The first [checker](orbit.cpp) draft missed the following trip of a line when it departed simultaneously and was counted later. An impossible wait above the fastest-line ceiling exposed the bug. The correction considers that line's next period, asserts total gap length and tests both wait bounds.

~~~sh
g++ -std=c++17 -O3 orbit.cpp -o /tmp/c2lead
/tmp/c2lead > orbit.txt
python3 -B orbit_summary.py > orbit_summary.txt
~~~

The [enumeration](orbit.txt) lists counts, ticks per hour, synchronized and maximum sum of squared tick gaps and number of orbits. All 2,015 rows agreed with primary results. The [summary](orbit_summary.txt) shows strict improvements over alignment for 0 pairs, 373 triples and 94 quadruples. Under primary triple rounding 198 of 1,001 reports had positive width and 117 reached six seconds. The maximum was 535/429 minutes.
