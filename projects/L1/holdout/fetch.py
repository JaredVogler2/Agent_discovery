"""Extract only the preselected weeks from EIA's second 2025 file."""
from pathlib import Path
import subprocess,sys,tempfile
WEEKS=('07-07','08-04','09-01','10-06','11-03','12-01')
if __name__=='__main__':
    src=Path('../retrieve.py').read_text()
    src=src.replace('2024','2025').replace("('Jan_Jun','Jul_Dec')","('Jul_Dec',)")
    src=src.replace('Path(__file__).resolve().parent','Path.cwd()')
    src=src[:src.index('WEEKS =')]+f'WEEKS = {WEEKS!r}\n'+src[src.index('BASE ='):]
    with tempfile.TemporaryDirectory() as tmp:
        p=Path(tmp)/'extract.py'
        p.write_text(src)
        subprocess.run([sys.executable,'-B',p],check=True)
