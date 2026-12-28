"""Post-review join on all retained station timestamps."""
from field_review import field
from fractions import Fraction
from datetime import datetime
import csv
retained={}
field(retained)
n=len(retained)
with open('observations.csv') as f:
    for row in csv.DictReader(f):
        key=(row['site'],datetime.fromisoformat(row['time']))
        assert retained.pop(key)==(Fraction(row['flow']),Fraction(row['stage']),row['quality'])
assert not retained
print('Matched station, timestamp, discharge, stage and discharge rating for',n,'visits.')
