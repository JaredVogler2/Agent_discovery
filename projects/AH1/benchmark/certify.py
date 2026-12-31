"""Audit feasible integer assignments in the original model without solving.

Rebuild all auxiliary bits from feasible profiles only after timing. Evaluate
the original matrix, bounds and objective with Python integers.
"""
import csv
import sys
import compare as m
from highs_direct import check_assignment, model_data


def main():
    rows=csv.writer(sys.stdout,lineterminator='\n')
    rows.writerow(['case','constraints','variables','audited_feasible_cost','first_run_cost','excess'])
    with open(sys.argv[1] if len(sys.argv)>1 else 'results/initial/compare_runs.csv') as f:
        first={r['case']:r for r in csv.DictReader(f) if r['method']=='highs' and r['round']=='1'}
    for key,case in m.cases(m.ROOT):
        matrix=model_data(case)
        bound,z=check_assignment(case,*matrix)
        observed=sum(case[-1]+1-int(i) for i in first[key]['cuts'].split())
        assert observed>=bound
        rows.writerow([key,len(matrix[2].lb),len(z),bound,observed,observed-bound])


if __name__=='__main__':
    if not __debug__:
        raise RuntimeError('Assertions required')
    main()
