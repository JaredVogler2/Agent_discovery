"""Reproduce a metadata-only access screen, without downloading model grids."""
from urllib.request import urlopen
from collections import Counter
from pathlib import Path
from xml.etree import ElementTree
import re,sys

for i,name in enumerate(('rday','rday2')):
    prefix=f'rap.20240511/rap.t0{i}z'
    url='https://noaa-rap-pds.s3.amazonaws.com/?list-type=2&prefix='+prefix
    data=(Path(sys.argv[1]+name).read_bytes() if len(sys.argv)>1 else urlopen(url,timeout=60).read())
    root=ElementTree.fromstring(data)
    assert root.findtext('{*}Prefix')==prefix and root.findtext('{*}IsTruncated')=='false'
    keys=[v.text for v in root.findall('.//{*}Key')]
    assert len(set(keys))==len(keys)
    print(url,len(keys))
    for family,count in sorted(Counter(re.sub(r'\d+','#',k[len(prefix):]) for k in keys).items()):
        print(count,family)
    for node in root.findall('{*}Contents'):
        if node.findtext('{*}Key').endswith('awip32f00.grib2'):
            print('f00 LastModified',node.findtext('{*}LastModified'))
