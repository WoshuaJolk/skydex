"""Replay geometric matching, containment tests, velocity-window integrals and radio controls offline."""
from pathlib import Path
from collections import Counter
from statistics import median
from math import sin,cos,radians,asin,sqrt,degrees,isclose,comb
import csv
HERE=Path(__file__).resolve().parent
def get(p):
    with open(HERE/p) as f:return list(csv.DictReader(f))
def sep(a,b):
    d,e=radians(float(a['dec'])),radians(float(b['dec']))
    return 7200*degrees(asin(sqrt(sin((d-e)/2)**2+cos(d)*cos(e)*sin(radians(float(a['ra'])-float(b['ra']))/2)**2)))
def main():
    proof=get('exact.csv')
    assert len(proof)==len(set(p['HI'] for p in proof))==630
    assert all(p['row2']==p['row3'] and p['cube2']==p['cube3'] for p in proof)
    assert sum(p['kflag2']!=p['kflag3'] for p in proof)==9
    print('TR2 within TR3, identical 40-column signatures and cube metadata',len(proof))
    d=get('positions.csv')
    a,b=[[r for r in d if r['release']==str(k)] for k in (1,3)]
    assert (len(a),len(b))==(353,1326)
    c={r['HI']:r for r in b}
    assert all(c[p['HI']]['id']==p['id3'] for p in proof)
    hits={}
    for rad,vel in [(15,30),(30,50),(60,100),(90,120)]:
        mates={r['HI']:[z for z in b if abs(float(r['v'])-float(z['v']))<=vel and sep(r,z)<=rad] for r in a}
        print('TR1 with TR3 counterparts',rad,'arcsec',vel,'km/s',sum(bool(m) for m in mates.values()))
        if rad==30:
            assert all(len(v)<=1 for v in mates.values())
            hits={k:v[0] for k,v in mates.items() if v}
    lost={r['HI'] for r in a if r['HI'] not in hits}
    assert len(hits)==len({r['HI'] for r in hits.values()})==285
    for field in ('peak','trough'):
        eq=sum(r['HI'] in hits and r[field]==hits[r['HI']][field] for r in a)
        count=Counter(z[field] for z in b)
        print('Exact',field,'matches',eq,'of',len(hits),'and',sum(count[r[field]] for r in a)-eq,'among',len(a)*len(b)-len(hits),'other pairs')
    print('No TR3 association',len(lost))
    ext=get('external.csv');survey=get('controls.csv'); overlaps=set()
    for catalog in ['TR3','6dF','Parkes','ASKAP12']:
        x=[r for r in survey if r['survey']==catalog]
        zero=next(t for t in x if t['shift_arcmin']=='0')
        ctl=[int(t['unmatched_subset']) for t in x if t['shift_arcmin']!='0']
        if catalog!='TR3':
            ids={e['HI'] for e in ext if e['survey']==catalog}
            assert len(ids)==int(zero['n_unique']) and len(ids&lost)==int(zero['unmatched_subset'])
            if catalog in ('6dF','Parkes'):overlaps |= ids&lost
        print(catalog,zero['n_unique'],'total,',zero['unmatched_subset'],'among unmatched,',sum(ctl),'across',len(ctl),'shifted lists of those unmatched')
    print('Distinct sources with Parkes catalog or 6dF match',len(overlaps))
    assert len(overlaps)==16
    # The survey's broad inspection window. This is a sensitivity test, not a reconstruction of visual adjudication.
    freq=lambda r:1420.40575179/(1+float(r['v'])/299792.458)
    loose={r['HI'] for r in a if not any(abs(freq(r)-freq(z))<=2 and sep(r,z)<=90 for z in b)}
    print('Broad cut, 90 arcsec and 2 MHz, unmatched with external associations',len(overlaps&loose),'of',len(loose))
    print('Sources within broad window only',sorted(lost-loose))
    assert loose<=lost and (len(loose),len(overlaps&loose))==(65,13)
    ngc=next(r for r in a if r['HI']=='J132018-242610')
    print('Nearest TR3 entry to NGC 5085, arcmin',round(min(sep(ngc,z) for z in b)/60,2))
    for t in [8,10]:
        bright={r['HI'] for r in a if r['HI'] in lost and float(r['sn'])>=t}
        print('TR1 S/N at least',t,'external',len(bright&overlaps),'of',len(bright))
    lines=get('measurements.csv')
    names={r['HI'] for r in a if r['HI'] in lost and 1000<=float(r['v'])<=12000}
    obs={(r['HI'],int(r['offset_arcmin'])):r for r in lines}
    assert len(lines)==len(obs)==108 and len(names)==36
    channels={}
    for r in get('profiles.csv'):
        channels.setdefault((r['HI'],int(r['offset'])),[]).append((float(r['v']),float(r['excess_mJy'])))
    for key,r in obs.items():
        cz=float(r['cz'])
        half=max(60.,float(r['w20']))/2
        s=channels[key]
        # Profile crop includes two-sided neighbors around every central window.
        assert s[1][0]<=cz-half and s[-2][0]>=cz+half
        flux=sum(y*(s[j+1][0]-s[j-1][0])/2000 for j,(v,y) in enumerate(s) if abs(v-cz)<=half)
        assert isclose(flux,float(r['flux']),abs_tol=.0001)
        assert isclose(float(r['score']),(flux-float(r['off_median']))/float(r['scatter']),abs_tol=.001)
    ex={'J132018-242610','J132402-243938'}
    for name in sorted(ex|{'J134401-240935','J132506-212109','J132118-193418'}):
        r=obs[name,0]
        print(name,'ASKAP scaled',r['expected_jy_kms'],'Parkes',r['flux'],'scatter',r['scatter'],'score',r['score'],'neighbours',r['neighbors'] or 'none')
    for label,subset in [('all',names),('excluding catalog matches',names-ex),('excluding catalog matches and possible beam confusion',{n for n in names-ex if not obs[n,0]['neighbors']})]:
        for fld in ('flux','flux_narrow','flux_wide'):
            center=[float(obs[k,0][fld]) for k in sorted(subset)]
            shifted=[.5*(float(obs[k,-45][fld])+float(obs[k,45][fld])) for k in sorted(subset)]
            delta=[a-b for a,b in zip(center,shifted)]
            print(label,fld,'N',len(delta),'positive',sum(d>0 for d in delta),'median paired difference',round(median(delta),3))
if __name__=='__main__': main()
