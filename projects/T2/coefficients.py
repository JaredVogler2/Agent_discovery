"""Extract numerical coefficients from the pinned public source, without running it."""
from pathlib import Path
import json,sys,re,hashlib
from urllib.request import urlopen

URL='https://raw.githubusercontent.com/sentinel-hub/custom-scripts/master/sentinel-2/fapar/script.js'
DIGEST='9933bc568fbeb4c07f5db69e1777659d10f032b58edf6be12b279c9b999cdbed'


def main(cache):
    cache.mkdir(exist_ok=True,parents=True)
    path=cache/'weights'
    if not path.exists():
        path.write_bytes(urlopen(URL,timeout=60).read())
    code=path.read_bytes()
    assert hashlib.sha256(code).hexdigest()==DIGEST
    text=code.decode()
    bounds=[]
    for line in text.splitlines():
        if '= normalize(' in line or '= denormalize(' in line:
            bounds.append([float(x.split(')')[0]) for x in line.split(', ')[-2:]])
    weights=[]
    for fn in ['neuron'+str(i) for i in range(1,6)]+['layer2']:
        block=text.split('function '+fn+'(')[1].split('var sum =')[1].split(';')[0]
        weights.append([float(x.replace(' ','')) for x in re.findall(r'[+-] +[0-9.]+',block)])
    assert len(bounds)==11 and list(map(len,weights))==[12]*5+[6]
    Path('response.json').write_text(json.dumps(dict(source=URL,sha256=DIGEST,bounds=bounds,weights=weights),indent=2)+'\n')


if __name__=='__main__':
    main(Path(sys.argv[1]))
