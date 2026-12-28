"""Replay archived calculations in a temporary checkout, without fetching observations."""
import argparse
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
from subprocess import run, check_output
from tempfile import TemporaryDirectory
import sys

# Within each study, run Python files and optionally compare stdout with a fixture.
suites={
    'AF1':'inputs compute=results.txt independent compare=compare.txt circle=circle.txt inactive=inactive.txt',
    'AG1':'',
    'AE2':'generate cycles contact directors=mechanics.txt independent compare=compare.txt reduced=reduced.txt positive=positive.txt figure',
    'AD3':'',
    'AC4':'search certify independent=independent.txt witness_check=witness_check.txt angle=angle.txt angle_check=angle_check.txt figures',
    'AD2':'evaluate=summary.txt independent compare=comparison.txt observer=observer.txt warning=warning.txt signed=signed.txt figure',
    'AD1':'',
    'AC3':'scan=summary.txt independent compare=comparison.txt extension=extension.txt figure',
    'AE1':'panel audit=audit.txt verify=verify.txt analyze=results.txt independent=independent.txt compare=compare.txt violations=violations.txt',
    'AB3':'generate independent sim=sim.txt witness=witness.txt certificate=certificate.txt figure',
    'AB2':'solve=summary.txt independent compare=comparison.txt band=band.txt figure',
    'AC2':'',
    'Z3':'',
    'AB1':'test independent=independent.txt timing=timing.txt smooth=smooth.txt quadrature=quadrature.txt figure',
    'AA4':'cells census independent=independent.txt validate=validation.txt rational certify=certify.txt photo=photo.txt figure',
    'Y2':'design=design.txt pressure=pressure.txt independent=independent.txt branches=branches.txt determinant=determinant.txt smooth=smooth.txt figure',
    'Y1':'original synthetic=synthetic.txt field color=color.txt history=history.txt summarize=summaries.txt independent=independent.txt peaks=peaks.txt prefix=prefix.txt figure',
    'Z1':'design certify sample independent=independent.txt figure',
    'X3':'design events=results.txt stress=stress.txt independent=independent.txt repeated=repeated.txt repeated_check figure',
    'AA3':'synthetic=synthetic.txt analyze:dev=dev-results.txt attribution:dev=dev-attribution.txt independent:dev-base-0.csv:dev-base-20.csv:dev-base-40.csv:dev-record-0.csv:dev-record-40.csv:dev-shift-0.csv:dev-shift-40.csv:dev-fine-0.csv:dev-fine-40.csv=independent-dev.txt analyze:transfer=transfer-results.txt attribution:transfer=transfer-attribution.txt independent:transfer-base-0.csv:transfer-base-20.csv:transfer-base-40.csv:transfer-record-0.csv:transfer-record-40.csv:transfer-shift-0.csv:transfer-shift-40.csv:transfer-fine-0.csv:transfer-fine-40.csv=independent-transfer.txt figure',
    'X2':'generate check response=results.txt independent=independent.txt eccentric=eccentric.txt finite=finite.txt verify=verification.txt figure',
    'AA1':'design contrast=results.txt rational=rational.txt independent=independent.txt continuous=continuous.txt figure',
    'V3':'prepare:train=calibration.txt audit_train=audit_train.txt prepare:test score=results.txt independent=independent.txt residual=residual.txt dual=dual.txt three_months=three_months.txt figure',
    'W2':'generate infer=results.txt independent=independent.txt exact=exact.txt timing=timing.txt balanced=balanced.txt grid=grid.txt figure',
    'W3':'study sensitivity independent=independent.txt offset offset_check=offset_check.txt nodes=nodes.txt figure',
    'U2':'analyze:dev=dev-results.txt analyze:hold=hold-results.txt analyze:early=early-results.txt independent:dev=independent-dev.txt independent:early=independent-early.txt sensitivity=sensitivity.txt figure',
    'Z2':'generate boundary=boundary.txt score=summary.txt independent=independent.txt magnitude=magnitude.txt design=design.txt figure',
    'V2':'validate=checks.txt evaluate=evaluation.txt independent=independent.txt precision=precision.txt carry_check=carry_check.txt vintage=vintage.txt figure',
    'S2':'catalog=catalog.txt figure',
    'Y3':'synthetic certificate=certificate.txt analysis independent=independent.txt dual=dual.txt figure',
    'Q4':'orbit=results.txt independent=independent.txt figure',
    'X1':'generate analyze=results.txt independent=independent.txt continuous=continuous.txt verify=verify.txt integer_check=integer_check.txt threshold=threshold.txt figure',
    'Q3':'audit=results.txt independent=independent.txt crosswalk split=split.txt figure',
    'W1':'generate checks=checks.txt experiment=experiment.txt independent=independent.txt generate_continuous rounding=rounding.txt schedules=schedules.txt continuous=continuous.txt plots',
    'O3':'check=check.txt historical=historical.txt independent=independent.txt bounds=bounds.txt figure',
    'N3':'audit_threshold=audit_threshold.txt predict:calibrate regenerate predict:predict independent=independent.txt evaluate=performance.txt figure',
    'L4':'exhaustive=exhaustive.txt replay_years independent=independent.txt compare24=compare24.txt chart',
    'M3':'order=order.txt panels=panels.txt independent=independent.txt turns=turns.txt edge=edge.txt figure',
    'V1':'align:0 report:0=results0.txt independent:0=independent0.txt align:1 report:1=results1.txt independent:1=independent1.txt worst=worst.txt pearson=secondary.txt narrow=narrow.txt figure',
    'K4':'analyze=results.txt controls=controls.txt independent=independent.txt overlap=overlap.txt figure',
    'U3':'tiny=tiny.txt study=study.txt stress=stress.txt direct=direct.txt normalized=normalized.txt compare figure',
    'U1':'analysis:0=results0.txt analysis:1=results1.txt independent:0=independent0.txt independent:1=independent1.txt geometry=geometry.txt figure',
    'T2':'analyze:valley analyze:iowa analyze:sierra lead:valley=valley-lead.txt lead:iowa:sierra=transfer-lead.txt source_check:valley source_check:iowa source_check:sierra moments check_moments=moment-check.txt upper=upper.txt figure',
    'T1':'bound=results.txt backward=backward.txt dual=dual.txt price_check=price_check.txt figure',
    'K3':'replay_phase:dev=dev.txt lead:dev=lead-dev.txt geometry=geometry.txt robust=robust.txt separation=separation.txt replay_phase:test=test.txt lead=lead-test.txt trim=trim.txt figure',
    'S1':'analyze:Iowa analyze:Illinois cumulative:Iowa=Iowa-lead.txt cumulative:Illinois=Illinois-lead.txt certify verify=verified.txt bounds figure',
    'S3':'score=scores.txt certificate=certificate.txt independent=independent.txt figure',
    'B1':'', 'D1':'', 'E1':'',
    'G1':'study followup',
    'G2':'study summarize=results.txt figure horizon=horizon.txt',
    'G3':'verify convex figure',
    'C1':'sweep family boxes figure',
    'G3a':'study phase figure',
    'H2':'enumerate_traces check=results.txt check_continuous=continuous.txt test_fast=fast.txt figure',
    'H4':'experiment figure',
    'G2R1':'enumerate_sets check=results.txt seasonal=seasonal.txt figure',
    'J2':'study figure gaps check_holdout',
    'G3b':'enumerate_gaps verify=results.txt independent figure residue=residue.txt residue_strong=residue_strong.txt',
    'H1':'verify=results.txt review_check figure',
    'H3':'study independent_review figure',
    'G2R2':'study review_check figure',
    'K1':'analyze=results.txt review_check figure holdout/validate=validation.txt',
    'G1a':'field=results.txt verify=tests.txt figure independent_review offsets=offsets.txt',
    'J1':'study costs independent_review cost_check figure',
    'J3':'analyze=results.txt sensitivity=exploratory.txt review_check figure holdout/../analyze=results.txt holdout/../sensitivity=omissions.txt holdout/transfer',
    'K2':'analyze=results.txt review_check figure precision=precision.txt precision_check',
    'L1':'study check audit figure review_check holdout/validate=validation.txt holdout/independent=review-results.txt holdout/counts=counts.txt',
    'L2':'exhaustive=exact.txt raster=raster.txt paths=paths.txt figure independent',
    'A3':'search audit independent_a3 bounds bound_verify figure',
    'M1':'grid=grid.txt reduction sat_check=sat.txt diameter=diameter.txt diameter_audit=diameter_audit.txt figure review_graph',
    'L3':'checks pulse=pulse.txt fractional=fraction.txt synthetic_check short_check pulse_figure analyze=results.txt fractional:--field=field_fits.txt field_compare guards guard_figure',
    'M2':'inputs checks independent figure',
    'H6':'inputs check independent classcheck corrected tight figure',
    'N4':'analyze:development analyze:holdout lead_check=lead_check.txt dependence=dependence.txt figure=figure.svg',
    'O2':'bounds=check.txt study:calibrate study:test sets=sets-check.txt figure lead_check:2016=lead_check.txt',
    'P1':'rigid=rigid.txt differentiate test=results.txt local=local.txt chains=chains.txt inertia=inertia.txt relaxation=relaxation.txt interp figure',
    'P2':'analyze=results.txt game=game.csv match transfer=lengths.txt blend_game=blend_game.csv blend_match certificate:witness=witness.txt certificate:gypsum=gypsum.txt certificate:reversal=reversal.txt verify=verified.csv bounds=bounds.txt figure=figure.svg',
    'P3':'analyze summarize=summary.csv caps=caps.txt cut=cut.txt ratings_check=ratings_check.txt interval=interval.txt compare figure=figure.svg',
    'P4':'exact sweep stress touch=touch.txt asymptotic predict=predict.txt domino_check=domino_check.txt figure',
    'Q2':'stations study independent=independent.txt crossing=crossing.txt finite=finite.txt figure',
    'R1':'screen analyze audit precision=precision.txt independent=independent.txt figure=figure.svg',
    'R2':'tiny=tiny.txt study=results.txt independent=independent.txt oracle=oracle.txt annual=annual.txt witnesses figure',
    'R3':'solver study:18=roundtrip18.txt study:20=roundtrip20.txt study:21=roundtrip21.txt check_density:18=review18.txt check_density:20=review20.txt check_density:21=review21.txt',
    'R4':'grid=grid.txt tangent=tangent.txt analytic=analytic.txt observed:calibrate=calibration.txt observed:test=observed.txt proxy_check=proxy_check.txt figure',
    'H8':'window direct finite summary=summary.txt area_check=area_check.txt lens_check figure',
    'B3':'grid=grid.txt decay=drift.txt verify small=small.txt check=check.txt figure',
    'H7':'generate test lead_check=lead_check.txt figure',
    'O1':'synthetic=synthetic.txt analyze:development=development.txt analyze:reserved=reserved.txt control:2016=control2016.csv control:2020=control2020.csv compare:development compare:reserved endpoints=endpoints.txt endpoint_check verify=verify.txt figure',
    'O4':'analyze:az=az-results.txt analyze:nm=nm-results.txt analyze:co=co-results.txt analyze:ut=ut-results.txt smooth:co=co-smooth.txt smooth:ut=ut-smooth.txt lead_check:az=az-lead.txt lead_check:nm=nm-lead.txt lead_check:co=co-lead.txt lead_check:ut=ut-lead.txt population=population.txt figure=figure.svg',
    'C2':'phase.cpp=phases.csv analyze=results.txt extension=extension.txt figure orbit.cpp=orbit.txt orbit_summary=orbit_summary.txt sparse.cpp=sparse.txt',
    'B4':'models test_welch supremum figure lead_check=lead_check.txt bound_check=bound_check.txt',
    'N1':'simulate study lead_check=lead_check.txt ellipse_input ellipse lead_ellipse=lead_ellipse.txt compare figure',
    'N2':'pair synthetic=synthetic.txt analyze=results.txt tolerance=sweep.txt figure family_check field_review compare_visits check_witnesses',
    'M4':'small=checks.txt apply=counts.txt independent gap_check=gap_check.txt figure audit=audit.txt subset_check=subset.txt',
}

def replay(root,name):
    base=root/'projects'/('B' if name=='B1' else name)
    if not suites[name]:
        check_output(['sh','replay.sh' if name in {'Z3','AC2','AD1','AD3','AG1'} else 'reproduce.sh'],cwd=base)
    for task in suites[name].split():
        script,_,fixture=task.partition('=')
        folder,_,module=script.partition('/')
        directory=base/folder if module else base
        program,*args=(module or folder).split(':')
        if program.endswith('.cpp'):
            binary=root.parent/(name+'-'+program[:-4])
            run(['g++','-std=c++17','-O3',program,'-o',binary],cwd=directory,check=True)
            blob=check_output([binary],cwd=directory)
        else:
            blob=check_output([sys.executable,'-B',program+'.py',*args],cwd=directory)
        if fixture and blob!=(directory/fixture).read_bytes():
            raise RuntimeError(f'{name} {task} stdout differs from fixture')
    run(['git','diff','--exit-code','--stat','HEAD','--','.'],cwd=base,check=True)
    print('ok',name,flush=True)

def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('studies',nargs='*',help='Space-separated IDs. Default runs all listed studies.')
    parser.add_argument('--jobs',default=1,type=int)
    parser.add_argument('--list',action='store_true')
    args=parser.parse_args()
    if args.list:
        print(' '.join(suites))
        return
    names=args.studies or list(suites)
    if set(names)-suites.keys() or len(set(names))!=len(names) or args.jobs<1:
        parser.error('Choose distinct supported IDs and a positive job count. See --list.')
    source=Path(__file__).resolve().parents[1]
    commit=check_output(['git','rev-parse','HEAD'],cwd=source,text=True).strip()
    print('commit',commit,flush=True)
    with TemporaryDirectory() as tmp:
        root=Path(tmp)/'snapshot'
        run(['git','clone','-q','--no-hardlinks','--no-checkout',source,root],check=True)
        run(['git','checkout','-q','--detach',commit],cwd=root,check=True)
        with ThreadPoolExecutor(args.jobs) as pool:
            list(pool.map(lambda n:replay(root,n),names))
        run([sys.executable,'-B','tools/check_archive.py'],cwd=root,check=True)
        run(['git','diff','--exit-code','--stat','HEAD'],cwd=root,check=True)

if __name__=='__main__':
    main()
