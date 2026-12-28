"""Post-result attribution audit of field changes, no repair labels inferred."""
from screen import groups,inspect
import csv
from collections import Counter

with open('changes.csv','w',newline='') as f:
    out=csv.writer(f)
    out.writerow(['state','era','release','n_loose','changes','top_three_pairs'])
    for (state,era),panel in groups():
        recs=[r for r in panel if isinstance(inspect(r,'loose'),dict)]
        for j in range(1,7):
            pairs=Counter((x[j-1]['surface'],x[j]['surface']) for x in recs
                          if x[j-1]['surface']!=x[j]['surface'])
            out.writerow([state,era,era+j,len(recs),sum(pairs.values()),pairs.most_common(3)])
