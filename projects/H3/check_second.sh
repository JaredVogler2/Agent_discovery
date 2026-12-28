#!/bin/sh
# Apply the independent verifier to panel two. Omit the panel-one site diagnostic.
sed -e 's/12842 13743 13968 13994 14739 24127 24229 94846/03947 13874 14733 23155 23185 24131 93819 94847/' -e 's|inputs/days.csv|replication/days.csv|g' -e '/^print("Salt Lake City/,$d' independent_review.py | python3 -B
