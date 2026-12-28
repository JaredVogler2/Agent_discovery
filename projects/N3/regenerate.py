"""Replay the challenge using the now disclosed seed."""
from hashlib import sha256
from pathlib import Path
from blind import make

seed = Path('seed.txt').read_text().strip()
assert sha256(seed.encode('ascii')).hexdigest() in Path('seed-commitment.md').read_text()
make(seed, 'key.csv')
assert sha256(Path('challenge.csv').read_bytes()).hexdigest() == Path('challenge.sha256').read_text().split()[0]
