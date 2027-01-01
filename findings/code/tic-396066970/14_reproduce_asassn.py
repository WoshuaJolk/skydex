"""Reproduce the annual paired ASAS-SN sampled losses from varchive CSV.
Usage: python3 reproduce_asassn.py /path/to/export.csv output.csv
No network permission is required; obtain the original export separately.
Calendar columns label BJD_TDB, not observer UTC timestamps.
"""
import csv, sys, math
from collections import defaultdict
from datetime import datetime, timedelta, timezone
from statistics import median
T0, P = 2458033.991612, 4.622708126
WINDOW = 6.0
VISIT_GAP = 0.02  # days; reconstructs the 83 stored visit medians
EPOCH = datetime(1970, 1, 1, tzinfo=timezone.utc)
def calendar(bjd):
    return EPOCH + timedelta(days=bjd-2440587.5)
def year_fraction(bjd):
    d=calendar(bjd); start=d.replace(month=1,day=1,hour=0,minute=0,second=0,microsecond=0)
    end=start.replace(year=start.year+1)
    return start.year + (d-start)/(end-start)
def build_visits(path):
    base, inside = defaultdict(list), defaultdict(list)
    nraw=nselected=0
    with open(path, newline='', encoding='utf-8-sig') as f:
        for row in csv.DictReader(line for line in f if not line.startswith('#')):
            if row['survey'] != 'asassn': continue
            nraw += 1
            if row['detected'].lower()!='true' or row['quality']!='0': continue
            try: bjd, mag, err = (float(row[k]) for k in ('bjd_tdb','mag','mag_err'))
            except ValueError: continue
            if not all(map(math.isfinite,(bjd,mag,err))) or err>=0.08: continue
            nselected += 1
            year=calendar(bjd).year
            cycle=round((bjd-T0)/P)
            offset=(bjd-T0-cycle*P)*24
            key=(row['band'],year,row['camera'])
            if abs(offset)>WINDOW: base[key].append(mag)
            else: inside[key+(cycle,)].append((bjd,mag,row['image_num'],row['field']))
    out=[]
    for (band,year,cam,cycle), rows in inside.items():
        off=base[(band,year,cam)]
        if not off: continue
        reference=median(off)
        visits=[]
        for r in sorted(rows):
            if not visits or r[0]-visits[-1][-1][0]>VISIT_GAP: visits.append([])
            visits[-1].append(r)
        for visit in visits:
            bjd=median([r[0] for r in visit])
            loss=median([100*(1-10**(-.4*(r[1]-reference))) for r in visit])
            out.append(dict(band=band,year=year,camera=cam,cycle=cycle,parity=cycle%2,bjd_tdb=bjd,date_bjd_calendar=calendar(bjd).date().isoformat(),decimal_year=year_fraction(bjd),loss_pct=loss,n=len(visit),baseline_mag=reference,baseline_n=len(off),image_ids=';'.join(str(r[2]) for r in visit),fields=';'.join(sorted(set(r[3] for r in visit)))))
    return nraw,nselected,out
def annual(rows):
    selected={}
    for r in sorted(rows,key=lambda t:t['bjd_tdb']):
        if r['n']<2: continue
        k=(r['band'],r['year'])
        if k not in selected or r['loss_pct']>selected[k]['loss_pct']: selected[k]=r
    out=[]
    for r in sorted(selected.values(),key=lambda t:t['bjd_tdb']):
        # Archive marks 2019 g annual paired depth below its 3-sigma screen.
        # This classification is descriptive, not a newly computed confidence limit.
        r=dict(r,plot_series='ASAS-SN '+r['band']+(' (below 3-sigma screen)' if r['band']=='g' and r['year']==2019 else ''))
        out.append(r)
    return out
def write(path, rows):
    with open(path,'w',newline='',encoding='utf-8') as f:
        w=csv.DictWriter(f,fieldnames=list(rows[0]));w.writeheader();w.writerows(rows)
if __name__=='__main__':
    if len(sys.argv)!=3: raise SystemExit(__doc__)
    nraw,nselected,visits=build_visits(sys.argv[1])
    out=annual(visits)
    write(sys.argv[2],out)
    print(f'{nraw} ASAS-SN rows; {nselected} retained; {len(visits)} visit medians including single exposures; {len(out)} annual paired points.')
