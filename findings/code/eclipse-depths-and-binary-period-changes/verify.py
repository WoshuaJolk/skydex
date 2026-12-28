"""Recompute results using Python 3.10+ and the attached CSVs. No network or packages needed."""
from collections import Counter, defaultdict
import csv
import math
from pathlib import Path

ROOT = Path(__file__).resolve().parent
PILOT = '1970196331555058176'
fsum = math.fsum


def read(name):
    """Return full identifiers and group labels, including for compact survey tables."""
    with (ROOT / name).open(encoding='utf-8', newline='') as f:
        rows = csv.DictReader(f)
        if not name.startswith(('ogle-', 'gaia-')):
            yield from rows
            return
        key = 'index' if name.startswith('ogle-') else 'gaia_dr4_source_id'
        group = 'E' if name.endswith('-e.csv') else 'U'
        ident = 0
        for row in rows:
            ident += int(row.pop(key + '_delta36'), 36)
            value = f'{ident:06d}' if key == 'index' else str(ident)
            yield {key: value, 'group': group, **row}


def fit(pairs, floor=100, equal=False):
    """Return the mean and the per-star contributions to its sampling error."""
    w = [1 if equal else 1 / (e*e + floor*floor) for x,e in pairs]
    total = fsum(w)
    m = fsum(a*x for a,(x,e) in zip(w,pairs))/total
    return m, [a*(x-m)/total for a,(x,e) in zip(w,pairs)]


def estimate(pairs, floor=100, equal=False):
    m, v = fit(pairs, floor, equal)
    return m, math.sqrt(fsum(u*u for u in v))


def line(name, n, m, se):
    print(f'{name:19s} {n:6}   {m:+7.3f} +/- {se:5.3f}   [{m-1.96*se:+7.3f}, {m+1.96*se:+7.3f}]')


def report(title, rows, floor):
    print('\n'+title)
    output = {}
    cells = defaultdict(float)
    for g in ('E','U','S'):
        a = [r for r in rows if r[0]==g]
        if not a:
            continue
        x = [(r[1],r[2]) for r in a]
        m,se = estimate(x,floor)
        output[g]=(len(a),m,se)
        line(g,*output[g])
        if g!='S':
            for r,v in zip(a,fit(x,floor)[1]):
                cells[r[3]] += v if g=='E' else -v
    n,m,s = output['E']
    k,p,q = output['U']
    output['gap']=(n+k,m-p,math.hypot(s,q))
    line('E minus U',*output['gap'])
    block = math.sqrt(len(cells)/(len(cells)-1)*fsum(v*v for v in cells.values()))
    print(f'Gap SE in {len(cells)} sky cells: {block:.3f}')
    return output


def ztf(sample):
    panel = list(read('catalog.csv'))
    assert len(panel)==len({r['dr4_id'] for r in panel})==8500
    inputs = {r['row']:r for r in read('ztf-'+sample+'-inputs.csv')}
    curves = defaultdict(list)
    for r in read('ztf-'+sample+'-fits.csv'):
        assert r['row'] in inputs and r['band'] in ['g','r']
        curves[r['row']].append((r['band'],float(r['rate']),float(r['error'])))
    rows, signed = [], Counter()
    counts = defaultdict(Counter)
    both = overlap = 0
    matches = Counter()
    for i,r in enumerate(panel,1):
        assert int(r['row'])==i and (r['sample']=='second')==(3000<i<=7000)
        if r['sample']!=sample:
            continue
        z = inputs[r['row']]
        p,q = float(z['period_d']),float(z['ratio'])
        g = r['group']
        assert {'E':.55<=p<.85 and q>=.9, 'U':.40<=p<.85 and .35<=q<.60,
                'S':.27<=p<.40 and q>=.80}[g]
        cc = curves[r['row']]
        bands = {b for b,x,e in cc}
        assert len(cc)==int(r['fitted_curves']) and len(bands)==int(r['distinct_filters'])
        if len(bands)==2:
            # This diagnostic uses the lowest-error fit per passband before the star-level cuts.
            (_,xg,eg),(_,xr,er) = [min((y for y in cc if y[0]==b),key=lambda y:y[2]) for b in ('g','r')]
            for name,ok in [('speed',abs(xr)>100),('quality',max(eg,er)<150 and max(100,4*er)<abs(xr)<5000)]:
                if ok:
                    matches[name]+=1
                    matches[name+'_same']+=int(xg*xr>0)
        counts[g][r['status']]+=1
        if not cc:
            assert r['status'] in ['C','F']
            continue
        w = fsum(e**-2 for b,x,e in cc)
        rate = fsum(x/e**2 for b,x,e in cc)/w
        err = 1/math.sqrt(w)
        status = 'E' if err>=600 else 'R' if abs(rate)>=2000+3*err else 'Y'
        assert status==r['status']
        if status=='Y':
            tile = math.floor(float(z['ra'])/2)*100+math.floor((float(z['dec'])+90)/2)
            rows.append((g,rate,err,tile,r['dr4_id']))
            both += len(bands)==2
            overlap += int(r['in_gaia_rates'])
            signed[g+' positive' if rate>0 else g+' negative' if rate<0 else g+' zero']+=1
    result = report('ZTF '+sample,rows,150)
    print('Requested / no curve / no fit / error / extreme / retained')
    for g in 'EUS':
        print(g, sum(counts[g].values()),*[counts[g][k] for k in 'CFERY'])
    print('Usable',len(rows),'both filters',both,'in Gaia rate table',overlap)
    print(dict(signed),dict(matches))
    if sample=='second':
        report('ZTF second, excluding pilot',[r for r in rows if r[4]!=PILOT],150)
        print('At 0.7 d, ms per year:',*[round(result[g][1]*.7*86400000*1e-8,2) for g in 'EU'])
    return result


def survey(prefix):
    a = []
    for path in sorted(ROOT.glob(prefix+'-*.csv')):
        for r in read(path.name):
            x,e = float(r['rate']),float(r['rate_error'])
            if abs(x)<2000+5*e:
                a.append((r['group'],x,e,int(r['tile']),r))
    report(prefix,a,100)
    if prefix=='gaia':
        for g in 'EU':
            xs = [(x,e) for k,x,e,t,r in a if k==g]
            line('Equal weights '+g,len(xs),*estimate(xs,equal=True))
        return
    for g in 'EU':
        sample = [v for v in a if v[0]==g]
        print(g,'contact',sum(int(y[4]['contact']) for y in sample),'of',len(sample))
        for flag,label in [('1','regular'),('0','irregular')]:
            xs = [(x,e) for k,x,e,t,r in sample if r['regular']==flag]
            line(g+' '+label,len(xs),*estimate(xs))
    # Same period distribution, then non-contact only with additional magnitude and depth bins.
    for matched in (False,True):
        strata=defaultdict(lambda:defaultdict(list))
        for g,x,e,t,r in a:
            if int(r['bin'])<0 or (matched and r['contact']=='1'):
                continue
            key = (r['bin'],r['I'],r['D']) if matched else r['bin']
            strata[key][g].append((x,e))
        cells=[]
        for z in strata.values():
            w=min(len(z['E']),len(z['U']))
            if w>=5:
                (x,s),(y,t)=[estimate(z[g]) for g in 'EU']
                cells.append((w,x-y,s*s+t*t,len(z['E'])+len(z['U'])))
        den=sum(c[0] for c in cells)
        line('Non-contact matched' if matched else 'Period matched',sum(c[3] for c in cells),
             fsum(w*m for w,m,v,n in cells)/den, math.sqrt(fsum(w*w*v for w,m,v,n in cells))/den)
    if prefix=='ogle-bulge':
        u=[(x,1/(e*e+10000)) for k,x,e,t,r in a if k=='U']
        tail=[(x,w) for x,w in u if abs(x)>100]
        print('Fast U:',len(tail),'of',len(u),'signed fraction',fsum(x*w for x,w in tail)/fsum(x*w for x,w in u))


def paired():
    a,b=[],[]
    for r in read('paired.csv'):
        k=float(r['period_d_o'])/float(r['period_d_g'])
        if min(abs(k*x-1) for x in (.5,1,2))>=.006:
            continue
        g,o=[(float(r['rate_'+s]),float(r['rate_error_'+s])) for s in ('g','o')]
        if all(abs(x)<2000+5*e for x,e in (g,o)):
            a.append(g)
            b.append(o)
    print('\nSame-star Gaia minus OGLE diagnostic')
    for same in (False,True):
        x,v=fit(a,equal=same)
        y,u=fit(b,equal=same)
        line('Uniform' if same else 'Weighted',len(a),x-y,math.sqrt(fsum((i-j)**2 for i,j in zip(v,u))))


if __name__=='__main__':
    print('Rates in 1e-8 per year. N, mean or difference, standard error and 95% interval.')
    for s in ('first','second'):
        ztf(s)
    for s in ('ogle-bulge','ogle-disk','gaia'):
        survey(s)
    paired()
    totals = Counter()
    for r in read('release-counts.csv'):
        totals.update({k:int(r[k]) for k in ['n_dr4','common','no_position','retained','ogle_match']})
    print('Gaia release counts',dict(totals))
    print('With positions',totals['common']-totals['no_position'],
          'retained without an OGLE match',totals['retained']-totals['ogle_match'])
