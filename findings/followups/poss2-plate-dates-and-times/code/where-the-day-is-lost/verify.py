"""Offline reproduction from the attached measurements. Run with Python 3.10+."""
import calendar
import csv
from collections import Counter, defaultdict
from datetime import date, datetime, timedelta
from fractions import Fraction as F
from itertools import product
import json
from pathlib import Path
from statistics import median

ROOT = Path(__file__).resolve().parent
time = datetime.fromisoformat
minute = timedelta(minutes=1)


def table(name):
    with (ROOT / name).open(encoding='utf-8', newline='') as f:
        return list(csv.DictReader(f))


def by_plate(name):
    rows = table(name)
    mapped = {r['plate']: r for r in rows}
    assert len(rows) == len(mapped)
    return mapped


def epoch(t, basis, use_clock):
    midnight = F((t.date() - date(2000,1,1)).days) - F(1,2)
    part = F(t.hour*60+t.minute, 1440) if use_clock else 0
    if basis == 'Julian':
        return 2000+(midnight+part)*4/1461
    if basis == 'Besselian':
        return 1900+(midnight+part+F('36524.68648'))/F('365.242198781')
    return t.year+((t.date()-date(t.year,1,1)).days+part)/(365+calendar.isleap(t.year))


def search(pairs):
    # Compare all rules on all plates. Use exact arithmetic near boundaries.
    rankings = []
    for basis, clock in product(('Julian','Besselian','calendar'), (False,True)):
        epochs = [epoch(t,basis,clock) for t,d in pairs]
        for digits in (2,3,4,5,6,None):
            values = []
            for x, (_,d) in zip(epochs,pairs):
                rounded = round(x,digits) if digits is not None else x
                year = int(rounded)
                values.append((year,rounded-year,(d-date(year,1,1)).days))
            for scale in (365,F('365.25'),F('365.2422'),'calendar'):
                raw = [(p*(365+calendar.isleap(y) if scale=='calendar' else scale),k)
                       for y,p,k in values]
                for mode, add in [('floor',0),('nearest',F(1,2))]:
                    matches = Counter(k-int(x+add) for x,k in raw)
                    for offset in (-1,0,1):
                        rankings.append((matches[offset],basis,clock,digits,scale,mode,offset))
    return sorted(rankings,key=lambda r:-r[0])


def dates(catalog):
    pairs = []
    for r in catalog.values():
        if not r['vi114_ObsY']:
            assert not r['parent_start_ut'] and r['dss_raw'].startswith('1952-08-22T05:53')
            continue
        t = datetime(2000,1,1,12) + round((F(r['vi114_ObsY'])-2000)*525960)*minute
        assert t == time(r['parent_start_ut'])
        d = date.fromisoformat(r['dss_raw'][:10])
        y, rem = divmod(round(epoch(t,'Julian',False)*10000),10000)
        assert d == date(y,1,1)+timedelta(days=rem*365//10000)
        pairs.append((t,d))
    n = len(pairs)
    days = len({t.date() for t,d in pairs})
    exceptions = sum((t.date()==d) != (t.year%4==1) for t,d in pairs)
    print(f'{n} dates reproduced on {days} distinct catalogue dates. {exceptions} year-rule exceptions.')
    rank = search(pairs)
    print(f'{len(rank)} variants, best {rank[0]}, next score {rank[1][0]}.')
    assert (len(catalog), n, days, exceptions) == (2702,2663,1210,30)
    assert len(rank)==864 and rank[0]==(n,'Julian',False,4,365,'floor',0) and rank[1][0]==2643


def endpoints():
    # Screened endpoints are saved to tenths of a minute. Use integer tenths for ties.
    records = json.loads((ROOT/'endpoints.json').read_text())
    offsets, calibration = {}, []
    for label,r in records.items():
        trails = [(round(a*10), round(b*10)) for _,a,b in r['trails']]
        groups = [[(x,y) for x,y in trails if max(abs(x-a),abs(y-b))<=30] for a,b in trails]
        g = max(groups,key=len,default=[])
        if len(g)<3 or len(g)*2<=len(trails):
            continue
        a,b = (median(v)/10 for v in zip(*g))
        offsets[label] = a
        excess = b-a-r['exposure_min']
        if r['series']!='placeholder' and abs(a)<=5 and abs(excess)<=5:
            calibration.append(excess)
    bias = median(calibration)/2
    print(f'Endpoint adjustment {bias:+.2f} min from {len(calibration)} comparisons.')
    assert len(calibration)==9 and bias==0.5
    return records, {k:v+bias for k,v in offsets.items()}


def paths():
    def key(r):
        return r['plate'],r['asteroid'],r['trial']
    scores = {key(r):r for r in table('scores.csv')}
    tracks = table('tracks.csv')
    assert len(scores)==len(tracks)==len({key(r) for r in tracks})==80
    tests = defaultdict(dict)
    for r in tracks:
        label, asteroid, trial = key(r)
        values = scores[key(r)]
        scan = {i:float(values[f'min_{i}']) for i in range(-30,31)}
        sides = [float(v) for k,v in values.items() if k.startswith('px_')]
        peak = max(scan,key=scan.get)
        assert len(sides)==34 and peak==int(r['best_shift_min'])
        for x,name in [(scan[0],'fixed_contrast'),(max(sides),'max_control_fixed'),
                       (scan[peak],'best_contrast')]:
            assert abs(x-float(r[name]))<0.00051
        tests[label,trial][asteroid] = (r,scan,max(sides),peak)
    return tests


def check():
    catalog = by_plate('catalog.csv')
    dates(catalog)
    records, shifts = endpoints()
    tests = paths()
    fixes = by_plate('corrections.csv')
    pending = by_plate('provisional.csv')
    assert len(pending)==5 and not (fixes.keys() & pending.keys())
    assert Counter(r['parent_status'] for r in fixes.values())=={
        'day from epoch only':6, 'provisional: hour angle disagrees':3}
    clocks_checked = {k for k,r in records.items() if r['series']=='clock'}
    changed = {k for k in clocks_checked if k in shifts and abs(shifts[k])>5}
    consistent = {k for k in clocks_checked if k in shifts and abs(shifts[k])<=5}
    assert all(time(records[k]['ref_ut'])==time(catalog[k]['parent_start_ut']) for k in clocks_checked)
    assert (len(clocks_checked),len(changed),len(consistent))==(42,6,6)
    print('42 clock checks. Six shifts over 5 min, six within 5 min, 30 inconclusive.')
    assert changed=={k for k,v in fixes.items() if v['change']=='clock'}
    nights = clocks = 0
    for label,r in fixes.items():
        old, new = r['parent_start_ut'], r['proposed_start_ut']
        assert old==catalog[label]['parent_start_ut'] and r['dss_raw']==catalog[label]['dss_raw']
        delta = int((time(new)-time(old))/minute)
        assert delta==int(r['delta_min'])
        group = tests[label,'proposed']
        day = r['change']=='date'
        if day:
            other = tests[label,'log date']
            assert group.keys()==other.keys() and len(group)==2 and delta%1440==0
        else:
            assert len(group)==3 and abs(shifts[label]-delta)<=0.5
        peaks = []
        for ast,(obs,scan,control,peak) in group.items():
            assert obs['tested_start_UT']==new and scan[0]>control
            if day:
                alt,q,c,_ = other[ast]
                assert alt['tested_start_UT']==old and q[0]<=c and scan[0]>q[0]
                nights += 1
            else:
                assert scan[0]>scan[-delta]
                assert abs(scan[-delta]-float(obs['contrast_log_clock']))<0.00051
                clocks += 1
            peaks.append(peak)
        if not day:
            assert abs(median(peaks))<=3
        print(label,old,'to',new,'peak offsets in minutes',peaks)
    assert (len(fixes), nights, clocks)==(9,6,18)
    print(f'{nights} date comparisons and {clocks} clock comparisons favor the proposed starts.')

    holders = by_plate('placeholders.csv')
    assert set(holders)=={k for k,r in catalog.items() if not r['vi114_ObsY']}
    support, header, near, count, selected = set(), set(), 0, 0, 0
    for label,r in holders.items():
        if not r['estimated_start_ut']:
            assert r['interpretation']=='no start'
            continue
        count += 1
        group = tests[label,'placeholder']
        assert len(group)>=2
        selected += len(group)
        assert all(obs['tested_start_UT']==r['estimated_start_ut'] and scan[0]>c
                   for obs,scan,c,peak in group.values())
        near += sum(abs(test[3])<=3 for test in group.values())>=2
        ref = time(records[label]['ref_ut'])
        diff = (ref-time(r['estimated_start_ut']))/minute
        if label in shifts and abs(shifts[label]+diff)<=3:
            support.add(label)
            if r['image_header_raw'].replace(' ','T')[:16]==r['estimated_start_ut']:
                header.add(label)
        assert (label in support)==(r['interpretation'] in ('matches header','both ends'))
    assert (len(holders),count,len(support),selected,near)==(39,17,7,50,15)
    assert header=={'SF01181'}
    print(f'{count} estimates, {len(support)} pass both ends, {header} already in header.')
    print(f'{selected} placeholder tracks. {near} plates have two or more peaks within 3 min.')

    late = by_plate('discrepancies.csv')
    passed = []
    for label,r in late.items():
        start = time(r['trail_mid_ut']) - minute*(float(r['exposure_min'])/2)
        diff = (start-time(catalog[label]['parent_start_ut']))/minute
        assert abs(diff)<=2 and abs(diff-float(r['from_midpoint_min']))<=0.051
        if label in shifts:
            assert abs(shifts[label])<=5 and shifts[label]==float(r['from_endpoints_min'])
            passed.append(label)
        else:
            assert not r['from_endpoints_min']
    assert len(late)==11 and len(passed)==3
    print(f'{len(late)} midpoint estimates within 2 min. Both ends support {passed}.')


if __name__=='__main__':
    if not __debug__:
        raise RuntimeError('Run without -O to enable the checks.')
    check()
