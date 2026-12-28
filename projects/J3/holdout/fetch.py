"""Reproduce the two primary BTS scripts with the literal year changed."""
from pathlib import Path
import sys,subprocess,tempfile
cache=Path(sys.argv[1]).resolve()/'bts-2025'
with tempfile.TemporaryDirectory() as work:
    for name in ('download.py','extract.py'):
        source=(Path('..')/name).read_text()
        assert source.count('2024')==1
        path=Path(work)/name
        path.write_text(source.replace('2024','2025'))
        subprocess.run([sys.executable,'-B',path,cache],check=True)
