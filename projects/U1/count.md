# Table count correction

The initial metadata assertion in prepare.py failed before signal acquisition. The table has 5+3+5=13 files per load. Therefore 40 race and 12 ball files overall, 20 races per split instead of 22. The [registered](protocol.md) fixed count thresholds of 12 usable, 8 shared anchors and 6 correct remain unchanged. The referenced abstract includes 40 recordings, so overlap is possible. No measured signal, speed or peak inspected before this correction.
