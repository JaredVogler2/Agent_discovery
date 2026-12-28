"""Retrieve only 2025, via the frozen K1 extractor."""
from pathlib import Path
import sys
sys.path.insert(0,'..')
import retrieve
retrieve.main(Path(sys.argv[1]), years=(2025,))
