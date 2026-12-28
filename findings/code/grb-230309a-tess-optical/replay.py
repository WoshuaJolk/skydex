#!/usr/bin/env python3
"""Recompute the GRB 230309A optical-candidate measurements and run consistency checks."""
from pathlib import Path
import argparse
import hashlib

def verify_local():
    root=Path(__file__).resolve().parent
    lines=(root/'sha256.txt').read_text().splitlines()
    for line in lines:
        digest,name=line.split('  ',1)
        source=root/name
        if Path(name).name!=name or hashlib.sha256(source.read_bytes()).hexdigest()!=digest:
            raise ValueError('Changed input '+name)
    print(f'Local receipt matches {len(lines)} numerical and text products')

def repeats():
    from photometry import load,same,check
    d=load('recurrence.csv')
    check(d.sector.is_unique,'Duplicate sector')
    for sec,rows in d.groupby('cadence'):
        print(f'{len(rows)} sectors at {sec} s, {rows.valid.sum():,} overlapping starts, max non-event Q {rows.high.max():.3f}, {rows.profile.sum()} passing the profile cuts at Q >= 5')
    event=d[d.sector==62].iloc[0]
    same(event.event_score,29.14329,.0001,'Separate 11-pixel download')
    print(f'200 s sensitivity experiments with Gaussian injections {d.recovered.sum()}/{d.added.sum()} above Q = 5')

def main():
    p=argparse.ArgumentParser(description=__doc__)
    options={
        'calibration':'Retrieve header, PRFs and the gamma-ray map',
        'sector':'Retrieve the 17 by 17 time series and rerun 1,200 centroid injections',
        'central':'Recompute the central 25 by 25 grid and later field measurements from MAST',
        'grid':'Recompute all 12 comparison tiles, including the central tile',
        'ffi':'Re-extract the 25 full-frame strips for this burst from STScI public data',
        'all-ffi':'Re-extract all 99 full-frame strips for the four original fields',
        'visits':'Retrieve and replay the adjacent-sector diagnostics',
        'repeat':'Retrieve and replay the additional sector sample',
        'render':'Regenerate figures and blink frames from attached pixels and the saved DR10 image',
        'legacy':'Also retrieve the original DR10 sky image and regenerate all figures'
    }
    for name,description in options.items():p.add_argument('--'+name,action='store_true',help=description)
    args=p.parse_args()
    verify_local()
    import photometry,alternatives,lightcurve,screen,field
    print('Replaying candidate measurements')
    solution=photometry.astrometry()
    alternatives.run(solution)
    lightcurve.run()
    screen.overview()
    field.preview()
    repeats()
    import recurrence
    recurrence.failed_repeats()
    if args.calibration or args.sector:
        import archive
        if args.calibration:
            archive.calibration()
            archive.localization()
        if args.sector:archive.sector62()
    if args.central or args.grid:field.rebuild(single=not args.grid)
    if args.ffi or args.all_ffi:screen.download(all_fields=args.all_ffi)
    if args.visits:
        import visits
        visits.run()
    if args.repeat:
        import recurrence
        recurrence.verify()
    if args.render or args.legacy:
        import render
        render.run(update_reference=args.legacy)
    print('Selected checks passed.')
if __name__=='__main__':main()
