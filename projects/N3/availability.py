"""Reproduce the calendar screen. Only Gadsden precipitation counts."""
from retrieve import *
def report(y):
    url=ROOT+f'hourly02/{y}/CRNH0203-{y}-AL_Gadsden_19_N.txt'
    source=fetch(url)
    rows=[r.split() for r in (CACHE/Path(url).name).read_text().splitlines()]
    return [y,*source,len(rows),sum(r[12]!='-9999.0' for r in rows)]
with ThreadPoolExecutor(3) as ex:
    save('availability','year url sha256 rows nonmissing'.split(),ex.map(report,range(2012,2023)))
