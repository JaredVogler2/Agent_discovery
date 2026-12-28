"""Reconstruct numerical comparison table from the marked public-domain transcription."""
from pathlib import Path
from hashlib import sha256
import csv,io


def read():
    with open('original.csv') as f:
        rows=list(csv.reader(f))[1:]
    out=io.StringIO()
    w=csv.writer(out,lineterminator='\n')
    w.writerow('rownames Depth Corrugated Biscuit Type_I Type_II_Red Type_II_Yellow Type_II_Gray Type_III'.split())
    for index,(name,thickness,*values) in enumerate(rows,1):
        assert int(name)==index and int(thickness)==(12 if index<10 else 8)
        w.writerow([index,index,*(int(v.rstrip('?') or 0) for v in values)])
    return out.getvalue().encode()


if __name__=='__main__':
    payload=read()
    p=Path('Nelson.csv')
    if p.exists():
        assert list(csv.reader(io.StringIO(payload.decode())) )==list(csv.reader(io.StringIO(p.read_text())))
    else:
        p.write_bytes(payload)
    print(sha256(payload).hexdigest())
