"""Recompute the fixed F146 forecast comparison from the adjacent derived data."""
import csv
import math
from collections import defaultdict
from pathlib import Path
from statistics import fmean,median


def calculate(rows,omit):
    by_date=defaultdict(list)
    for row in rows:
        if row['date'] in omit:
            continue
        measurements=[float(row[k]) for k in ('psf','aperture')]
        models=[float(row[k]) for k in ('fixed','equal')]
        if not all(map(math.isfinite,measurements+models)):
            raise ValueError('Non-finite measurements')
        by_date[row['date']].append([fmean(abs(a-v) for v in measurements) for a in models])
    errors=[fmean(fmean(x[j] for x in group) for group in by_date.values()) for j in range(2)]
    return len(by_date),sum(map(len,by_date.values())),*errors


def additional():
    def read(name):
        with Path(__file__).with_name(name).open(encoding='utf-8-sig',newline='') as stream:
            return list(csv.DictReader(stream))
    groups=defaultdict(list)
    for r in read('edge_stars.csv'):
        if r['group']!='edge' or r['frame'] not in ('2','4'):raise ValueError('Incorrect edge group')
        groups[r['key']].append(r)
    if any(sorted(q['frame'] for q in values)!=['2','4'] for values in groups.values()):
        raise ValueError('Incomplete edge pair')
    def losses(rows):
        return [float(r[k+'_loss']) for r in rows for k in ('profile','aperture')]
    def closer(rows,aperture):
        return sum(abs(float(r[k+'_loss'])-float(r['alternating']))<abs(float(r[k+'_loss'])-float(r['equal']))
                   for r in rows for k in ('profile',aperture))
    target=groups.pop('WFI14-059937')
    low,high=min(losses(target)),max(losses(target))
    extreme=sum(min(losses(rows))>=low for rows in groups.values())
    print(f'Edge catalog  {low:.4f}% to {high:.4f}%  as deep {extreme}/{len(groups)}  unequal {closer(target,"aperture")}/4')
    images=[r for r in read('edge_images.csv') if r['primary']=='True']
    for mode in ('zero flags','corrected jumps'):
        pairs=[r for r in images if r['mode']==mode and r['profile_loss'] and r['ap26_loss']]
        preference=f'unequal {closer(pairs,"ap26")}/{2*len(pairs)}' if pairs else 'no comparison'
        print(f'Edge images  {mode}  usable {len(pairs)}/2  {preference}')
    values=[float(r['loss']) for r in read('edge_change.csv') if r['available']=='True']
    print(f'Change between frames in loss units  {min(values):.4f}% to {max(values):.4f}%')


def main():
    with Path(__file__).with_name('exposures.csv').open(encoding='utf-8-sig',newline='') as stream:
        rows=list(csv.DictReader(stream))
    if len({r['product'] for r in rows})!=len(rows):
        raise ValueError('Repeated product')
    edge={r['date'] for r in rows if r['edge']=='True'}
    if edge!={'2026-10-11'}:
        raise ValueError('Unexpected detector-edge flags')
    checks=[('main',edge),('keep edge',set()),('omit December',edge|{'2026-12-08'}),
            ('omit Oct 18',edge|{'2026-10-18'}),('omit both deep dates',edge|{'2026-12-08','2026-10-18'})]
    print('test,dates,images,alternating_mae_pp,equal_mae_pp')
    for name,omit in checks:
        n,m,a,b=calculate(rows,omit)
        print(f'{name},{n},{m},{a:.9f},{b:.9f}')
    with Path(__file__).with_name('trials.csv').open(encoding='utf-8-sig',newline='') as stream:
        trials=list(csv.DictReader(stream))
    with Path(__file__).with_name('rates.csv').open(encoding='utf-8-sig',newline='') as stream:
        scene=list(csv.DictReader(stream))
    for d in ['15','17']:
        for site in ['central','toward neighbor','opposite']:
            used=[r for r in trials if r['det']==d and r['placement']==site]
            num=sum(bool(q['error']) and float(q['error'])<=.10+1.e-10 for q in used)
            print(f'WFI{d} {site} recovered {num}/{len(used)}')
        def value(key,role):
            return median(float(r['star_'+key]) for r in scene if r['det']==d and r['role']==role
                          and r['catalog']=='usable' and r['star_'+key])
        level=value('59937','reference')
        for key in ('59937','58088','14199'):
            ref=value(key,'reference')
            change=ref-value(key,'external')
            print(f'WFI{d} {key} loss {100*change/level:.4f}% of 59937  {100*change/ref:.4f}% of its own reference')
    print('Absolute errors use equal weight per date. Positive input values are losses.')
    print('Models were supplied as fixed predictions. This does not extract pixels or refit a period.')


def read_csv(name):
    with Path(__file__).with_name(name).open(encoding='utf-8-sig',newline='') as stream:
        return list(csv.DictReader(stream))


def finite(value):
    v=float(value)
    if not math.isfinite(v):
        raise ValueError('Invalid number')
    return v


def predict(hours,model,dual,seconds=0.):
    """Evaluate one or two trapezoids, with each ramp specified as a fraction of duration."""
    orbital=finite(model['orbit_h'])+seconds/3600
    if orbital<=0:raise ValueError('Invalid period')
    phase=hours-finite(model['main_offset_h'])
    loss=0.
    for prefix in (('main','secondary') if dual else ('main',)):
        if prefix=='secondary':
            phase-=orbital/2+finite(model['secondary_shift_h'])
        dt=abs(math.remainder(phase,orbital))
        width=finite(model[prefix+'_width_h'])
        ramp=finite(model[prefix+'_ramp'])
        if not 0<width<orbital or not 0<ramp<=.5:raise ValueError('Invalid duration')
        fraction=max(0.,min(1.,(.5-dt/width)/ramp))
        loss+=fraction*finite(model[prefix+'_pct'])
    return loss


def verified(a,b,where,tolerance=.00001):
    if abs(finite(a)-finite(b))>tolerance:
        raise ValueError('Discrepancy in '+where)


def outside(rows,epochs,models):
    hours={r['utc_mjd']:finite(r['hours']) for r in epochs}
    if len(hours)!=13 or set(hours)!={r['mjd'] for r in rows}:raise ValueError('Outside dates')
    visits=defaultdict(list)
    for r in rows:
        h=hours[r['mjd']]
        verified(predict(h,models['alternating'],True),r['fixed'],'unequal prediction',.0001)
        verified(predict(h,models['equal'],False),r['equal'],'equal prediction',.0001)
        if r['edge']=='False':
            visits[r['date']].append((h,finite(r['psf']),finite(r['aperture'])))
    if len(visits)!=7:raise ValueError('Date count')
    return visits


def error(data,model,dual,adjustment=0.):
    err=[]
    for h,a,b in data:
        prediction=predict(h,model,dual,adjustment) if model else 0.
        err.append((abs(a-prediction)+abs(b-prediction))/2.)
    return fmean(err)


def date_error(visits,model,dual):
    return fmean(error(epoch,model,dual) for epoch in visits.values())


def held(models,clocks):
    """Define comparison samples only from the unweighted profile predictions."""
    rows=read_csv('held.csv')
    if len(rows)!=69 or len({r['bmjd'] for r in rows})!=69 or [int(r['idx']) for r in rows]!=list(range(69)):
        raise ValueError('Expected 69 distinct interleaved samples')
    light=[]
    for row in rows:
        h=24*(finite(row['bmjd'])-clocks['spacecraft_bmjd'])
        a=predict(h,models['alternating'],True,clocks['alternating_s'])
        e=predict(h,models['equal'],False,clocks['equal_s'])
        light.append([h,100*(1-finite(row['psf'])),100*(1-finite(row['aperture'])),a,e])
    base=[r for r in light if max(r[3:])<.05]
    if len(base)<10:raise ValueError('Insufficient baseline')
    for j in (1,2):
        offset=median(r[j] for r in base)
        for r in light:r[j]-=offset
    active=[r for r in light if max(r[3:])>=.5]
    if len(active)!=12:raise ValueError('Comparison count')
    for name,group in [('all',light),('active',active)]:
        for j,key in [(1,'profile'),(2,'aperture')]:
            a,e=(fmean(abs(r[j]-r[k]) for r in group) for k in (3,4))
            print(f'Interleaved {name} {key}  n={len(group)}  unequal={a:.6f}  equal={e:.6f} pp')
    return [r[:3] for r in active]


def refits(visits,active,clocks):
    from statistics import quantiles
    a=read_csv('alternating.csv')
    e=read_csv('equal.csv')
    groups=defaultdict(dict)
    for x,y in zip(a,e,strict=True):
        ch=x['channel']
        j=int(x['draw'])
        if x['usable']!='True' or (ch,j)!=(y['channel'],int(y['draw'])) or j in groups[ch]:
            raise ValueError('Mismatched or repeated fit')
        aa=date_error(visits,x,True)
        ee=date_error(visits,y,False)
        verified(aa,x['alternating_error'],'seven dates, unequal')
        verified(ee,x['equal_error'],'seven dates, equal')
        held_a=error(active,x,True,clocks['alternating_s'])
        held_e=error(active,y,False,clocks['equal_s'])
        groups[ch][j]=(ee-aa,held_e-held_a,finite(x['orbit_h']))
    if set(groups)!={'psf','aperture'}:raise ValueError('Method labels')
    for ch,records in groups.items():
        if set(records)!=set(range(384)):raise ValueError('Refit count')
        outside,interleaved,period=zip(*records.values())
        bounds=quantiles(period,n=20,method='inclusive')
        wins=lambda values:sum(v>1.e-9 for v in values)
        print(f'{ch}  seven dates {wins(outside)}/384  interleaved {wins(interleaved)}/384  period 5th to 95th {bounds[0]:.4f} to {bounds[-1]:.4f} h')
    print('These are reweightings of the same observations. Their fractions do not measure discovery probabilities.')


def audit():
    import json
    models={m['model']:m for m in read_csv('models.csv')}
    clocks=json.loads(Path(__file__).with_name('clocks.json').read_text(encoding='utf-8-sig'))
    visits=outside(read_csv('exposures.csv'),read_csv('epochs.csv'),models)
    print(f'No change across seven dates  MAE={date_error(visits,None,False):.6f} pp')
    active=held(models,clocks)
    refits(visits,active,clocks)
    for n in read_csv('nearby.csv'):
        if n['name']=='4658164681402190336':
            print(f"{n['visit']}  source nearest the Gaia variable: {finite(n['profile_pct']):.4f}%  target: {finite(n['reference_profile_pct']):.4f}%")


if __name__=='__main__':
    main()
    additional()
    audit()

# Recalculate the November objective from the fitted parameters and input fluxes.
# This portion can also be imported separately for local table generation.
import math
from collections import defaultdict
from statistics import median,fmean


def figure_rows(data,model):
    center=float(model['main_offset_h'])
    period=float(model['orbit_h'])
    offset=float(model['secondary_shift_h'])
    bins=defaultdict(lambda:defaultdict(list))
    for r in data:
        if r['visit'] not in ('early','main'):continue
        early=r['visit']=='early'
        dt=math.remainder(float(r['hours'])-center-(period/2+offset if early else 0.),period)
        if -3.<=dt<3.:
            bins[math.floor(10*dt)]['nov17' if early else 'nov29_30'].append(float(r['psf_pct']))
    table=[]
    for n,pair in sorted(bins.items()):
        row={'hours':(n+.5)/10.}
        for k in ('nov17','nov29_30'):
            row[k]=median(pair[k]) if pair[k] else ''
            row[k+'_n']=len(pair[k])
        table.append(row)
    return table


def chart_points(table):
    pairs=[[[float(row['hours']),float(row[k])] for row in table if row[k]!=''] for k in ('nov17','nov29_30')]
    def digits(group):
        span=(max(group)-min(group)) or abs(group[0]) or 1.
        return max(0,-math.floor(math.log10(span/2000.)))
    dx,dy=[digits([row[j] for group in pairs for row in group]) for j in (0,1)]
    return [[[round(x,dx),round(y,dy)] for x,y in group] for group in pairs]


def residual_sum(epochs,fitted):
    dual=fitted['model']=='alternating'
    groups=defaultdict(list)
    for row in epochs:
        h=finite(row['hours'])
        residual=finite(row['psf_pct'])+predict(h,fitted,dual)
        weight=finite(row['scale_pct'])**-2
        key=row['band'] if row['visit']=='color' else row['visit']
        groups[key].append((h,residual,weight))
    total=0.
    for group,points in groups.items():
        norm=math.fsum(w for h,y,w in points)
        x0=math.fsum(w*h for h,y,w in points)/norm
        y0=math.fsum(w*y for h,y,w in points)/norm
        slope=0.
        if group in ('main','early'):
            slope=math.fsum(w*(y-y0)*(h-x0) for h,y,w in points)/math.fsum(w*(h-x0)**2 for h,y,w in points)
        total+=math.fsum(w*(y-y0-slope*(h-x0))**2 for h,y,w in points)
    return total


def check_grid():
    epochs=read_csv('november.csv')
    test=read_csv('held.csv')+read_csv('exposures.csv')
    if len({r['product'] for r in epochs})!=1262 or len(epochs)!=1262:raise ValueError('November inputs')
    if {r['product'] for r in epochs}&{r['product'] for r in test}:raise ValueError('Overlap with test data')
    grid=read_csv('grid.csv')
    if len({(r['model'],int(r['half_count'])) for r in grid})!=142 or len(grid)!=142:raise ValueError('Grid')
    if not all({int(r['half_count']) for r in grid if r['model']==k}==set(range(1,72)) for k in ('alternating','equal')):
        raise ValueError('Alias coverage')
    for fit in grid:
        verified(residual_sum(epochs,fit),fit['loss'],'November grid',.00002)
    print('Checked 142 November solutions, including fitted offsets and slopes.')
    for tag in ('equal','alternating'):
        best=min((r for r in grid if r['model']==tag),key=lambda r:float(r['loss']))
        print(f"{tag}  count={best['half_count']}  weighted residual sum={float(best['loss']):.5f}")
    rows=figure_rows(epochs,best)
    stored=read_csv('figure.csv')
    if [{k:str(v) for k,v in r.items()} for r in rows]!=stored:raise ValueError('Figure data changed')
    print('Chart samples near minimum',*[len(a) for a in chart_points(rows)])
    gap=outside(read_csv('exposures.csv'),read_csv('epochs.csv'),{r['model']:r for r in read_csv('models.csv')})
    for omit in ((),('2026-10-18','2026-12-08')):
        selected={k:v for k,v in gap.items() if k not in omit}
        base_error=date_error(selected,best,True)
        offset=float(best['main_offset_h'])
        period=float(best['orbit_h'])
        at_least_as_good=0
        for j in range(3600):
            shifted=dict(best,main_offset_h=offset+period*j/3600)
            at_least_as_good+=date_error(selected,shifted,True)<=base_error+1.e-7
        print(f'{len(selected)} dates, shifts matching or beating the original including zero  {at_least_as_good}/3600')
    print('This is a phase sensitivity test on previously examined dates. It is not a false alarm rate.')


if __name__=='__main__':
    check_grid()
