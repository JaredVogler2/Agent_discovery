"""Run the two annual analyses and compare their summary text."""
import subprocess,sys
from pathlib import Path
base=Path(__file__).resolve().parent
for panel in [base,base/'2024']:
    for name,fixture in [('field',None),('summarize','summary'),('release','release')]:
        blob=subprocess.check_output([sys.executable,'-B',str(base/(name+'.py'))],cwd=panel)
        if fixture:assert blob==(panel/(fixture+'.txt')).read_bytes(),(panel,name)
