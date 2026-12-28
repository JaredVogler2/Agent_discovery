"""Validate links, queue and manifests in a checkout. No network or external dependencies."""
from pathlib import Path
from hashlib import sha256
import csv
import re
import runpy
import subprocess
from xml.etree import ElementTree

tracked=set(subprocess.check_output(['git','ls-files','-z'],text=True).strip('\0').split('\0'))
root=Path.cwd()
runpy.run_path('tools/check_queue.py')
links=hashes=figures=0
for filename in sorted(tracked):
    path=Path(filename)
    if path.suffix in ('.txt','.csv','.json','.gz','.svg') and not path.stat().st_size:
        raise ValueError(('empty evidence file',path))
    if path.suffix=='.md':
        for href in re.findall(r'\]\(([^)]+)\)',path.read_text()):
            if href.startswith(('https:','http:','#','mailto:')):
                continue
            target=(path.parent / href.split('#')[0]).resolve().relative_to(root)
            if str(target) not in tracked and not target.is_dir():
                raise ValueError((path,href))
            links+=1
    if path.name in ('SHA256SUMS','checksums.sha256','inputs.sha256','checksums.txt'):
        for line in path.read_text().splitlines():
            if not line:
                continue
            expected,name=line.split(maxsplit=1)
            data=path.parent / name
            if sha256(data.read_bytes()).hexdigest()!=expected:
                raise ValueError(('checksum',data))
            hashes+=1
    if path.suffix=='.svg':
        assert ElementTree.parse(path).getroot().tag.endswith('svg'),path
        figures+=1
with open('queue.csv') as f:
    for r in csv.DictReader(f):
        assert r['evidence'] in tracked,r
print(links,'local links,',hashes,'manifest entries and',figures,'SVG files checked')
