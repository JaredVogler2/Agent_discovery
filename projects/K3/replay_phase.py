"""Combine the two phase outputs in the archived order."""
import subprocess,sys
for task in ('run.py','summary.py'):
    subprocess.run([sys.executable,'-B',task,sys.argv[1]],check=True)
