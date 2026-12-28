"""Recreate EIA reliability display inputs via the archived public workbook."""
import csv, hashlib, io, sys, zipfile
from decimal import Decimal, ROUND_HALF_UP
from urllib.request import urlopen
from pathlib import Path
import openpyxl

URL='https://www.eia.gov/electricity/data/eia861/archive/zip/f8612024.zip'
archive=Path(sys.argv[1]).read_bytes() if len(sys.argv)>1 else urlopen(URL,timeout=120).read()
book=zipfile.ZipFile(io.BytesIO(archive)).read('Reliability_2024.xlsx')
for source in (archive,book):
    print(hashlib.sha256(source).hexdigest())
sheet=openpyxl.load_workbook(io.BytesIO(book),read_only=True,data_only=True)['Reliability_States']
def display(v):
    if isinstance(v,(int,float)):
        return Decimal(str(v)).quantize(Decimal('.001'),rounding=ROUND_HALF_UP)
    return ''
with open('input.csv','w') as f:
    wr=csv.writer(f,lineterminator='\n')
    wr.writerow(['row','utility','state','D','F','A','DnoM','FnoM','AnoM','DnoL','FnoL','AnoL','N'])
    for i,row in enumerate(sheet.iter_rows(min_row=4,values_only=True),4):
        if row[0]!=2024: continue
        wr.writerow([i,row[1],row[3],*map(display,row[5:14]),row[14] if isinstance(row[14],(int,float)) else ''])
