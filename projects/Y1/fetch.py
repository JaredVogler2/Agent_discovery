"""Retrieve the small public archdata example in Rdatasets CSV format."""
from urllib.request import urlopen
from pathlib import Path
from hashlib import sha256

url='https://vincentarelbundock.github.io/Rdatasets/csv/archdata/Nelson.csv'
payload=urlopen(url,timeout=30).read()
print(url, sha256(payload).hexdigest())
Path('Nelson.csv').write_bytes(payload)
