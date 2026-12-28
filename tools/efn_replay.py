"""Replay EFN-derived comparisons in a temporary export of a named Git commit."""
from hashlib import sha256
from pathlib import Path
from subprocess import check_output
from tempfile import TemporaryDirectory
from io import BytesIO
import sys, tarfile

root=Path(__file__).resolve().parents[1]
commit=check_output(['git','rev-parse','HEAD'],cwd=root,text=True).strip()
print('commit',commit,flush=True)
with TemporaryDirectory() as tmp:
    base=Path(tmp)/'projects/S2'
    archive=check_output(['git','archive',commit,'projects/S2'],cwd=root)
    with tarfile.open(fileobj=BytesIO(archive)) as bundle:
        bundle.extractall(tmp,filter='data')
    def run(program,*args):
        return check_output([sys.executable,'-B',program+'.py',*args],cwd=base)
    if len(sys.argv)>2:
        raise SystemExit('Usage: python3 tools/efn_replay.py [normalized-data-directory]')
    if len(sys.argv)==2:
        cache=Path(sys.argv[1]).resolve()
    else:
        cache=Path(tmp)/'observations'
        run('retrieve',cache,'efn','terminal')
    for entry in (base/'sources.txt').read_text().splitlines():
        name,_,digest=entry.split()
        if name!='jpl.csv' and sha256((cache/name).read_bytes()).hexdigest()!=digest:
            raise ValueError('source digest mismatch: '+name)
    tables=['stage.csv','witness.csv']
    expected={name:(base/name).read_bytes() for name in tables}
    efn=cache/'efn.csv'
    for program,args in [('pair',[efn]),('terminal',[efn,cache/'terminal.csv']),
                         ('independent',[efn]),('lastcheck',[cache])]:
        if run(program,*args)!=(base/(program+'.txt')).read_bytes():
            raise ValueError('stdout mismatch: '+program)
    for name in tables:
        if (base/name).read_bytes()!=expected[name]:
            raise ValueError('table mismatch: '+name)
    print('EFN source hashes, four outputs and two tables matched')

