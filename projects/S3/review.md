# Independent reconstruction

The lead used the protocol and [availability bits](masks.csv) before receiving the investigator’s scores. The [second implementation](independent.py) enumerates subsets by size, scores each integer lag using cleared denominators and ranks opposite-sign pairs by exact rational margins. The [output](independent.txt) agrees on 230 unique reversals, 134 at 0.5%, 62 at 1%, the same best mask, and three then one reversals in 43 then 46 eligible archive entries at 0.5%. Shared inputs leave extraction errors possible.

In the separate [continuous certificate](certificate.py), the squared distance denominator is a power of two. Repeated integer square roots enclose the successive fractional powers, and rounding each product outward preserves the inequalities. For each interval the sum of separate upper bounds dominates the score everywhere on it. Outside the support every term decreases outward. Comparing that bound to one point on the opposite half suffices to exclude every incorrect sign, without locating an exact optimizer. This is an inspection of the investigator’s certificate. Only the discrete calculation was independently reimplemented.

The archive exercise carries over missingness patterns only. Real temperature observations could involve motion, changing availability and nonuniform structure absent here.
