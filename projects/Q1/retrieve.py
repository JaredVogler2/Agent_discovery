"""Official calibration files are retrieved locally. Keep them out of the repository."""
from pathlib import Path
import urllib.request,hashlib,sys
folder = Path(sys.argv[1])
folder.mkdir(parents=True,exist_ok=True)
for name in ('intcal20','marine20'):
    url = f'https://www.intcal.org/curves/{name}.14c'
    data = urllib.request.urlopen(url,timeout=60).read()
    assert b'CAL BP' in data and len(data)>10000
    (folder/f'{name}.14c').write_bytes(data)
    print(hashlib.sha256(data).hexdigest(),f'{name}.14c')
