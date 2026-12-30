from analysis import *
import yaml
from datetime import date,timedelta
ID='tic-309149950-01'
G=E['gaia'][0]
D3=E['dr3']
def field():
    return np.array([[(a['ra']-G['ra'])*3600*np.cos(np.deg2rad(G['dec'])),(a['dec']-G['dec'])*3600,a['phot_g_mean_mag']] for a in E['gaia']])

def neighbors():
    x,y,g=field()[1:].T
    sep=np.hypot(x,y)
    req=(1+10**(.4*(g-G['phot_g_mean_mag'])))*Q['dep']/1e4
    return sorted((d,u,v,m,f) for d,u,v,m,f in zip(sep,x,y,g,req) if d<=30 and f<=100)

def facts(r):
    c=r['checks']
    def dep(i):
        v=c[i]
        return f"{v['ppm']:,} ± {v['err']}" if v else 'No transit'
    def size(a):
        radius=a['k']*R*109.076
        return f"{radius:.2f} ± {radius*np.hypot(a['errors'][2]/a['k'],float(star['srad_e'])/R):.2f}"
    table='\n'.join(f"| {date(2027,1,1)+timedelta(days=int(t-2461406.5))} | {i} | {t:.6f} | {e:.1f} |" for i,t,e in r['events'][::5])
    sectors='\n'.join(f"| {i} | {dep(i)} | {c[i]['ntr'] if c[i] else 0} |" for i in c if i.isdigit())
    cone='\n'.join(f'| {d:.2f} | {x:+.1f} | {y:+.1f} | {g:.2f} | {f:.2f}% |' for d,x,y,g,f in neighbors())
    n,K,sK=r['rv']
    def loc(key):
        a=E[key]
        return f"({a['dip_EN'][0]:+.1f}″, {a['dip_EN'][1]:+.1f}″) = {a['target_dist']:.1f}σ"
    disclosure=(
        f"Strong Planet Candidate — NOT statistically validated. TRICERATOPS FPP = {E['tric']['FPP']:.4f}, NFPP = {E['tric']['NFPP']:.4f}. Both exceed the validation thresholds (FPP < 0.015, NFPP < 0.001). "
        f"Independent recovery of TIC 309149950.01, reported by Marc Faschian on ExoFOP on 11 December 2026. "
        f"In sectors unseen by this hunt, QLP gives {dep('qlp')} ppm. Custom TESSCut photometry includes an anomalous S95 event at BTJD 3901.308 ({dep('event')} ppm). "
        f"With all events the unseen pixel depth is {dep('pixels')} ppm ({c['pixels']['snr']}σ), the difference-image centroid (east, north) is {loc('location')} and joint Rp is {size(r)} R⊕. "
        f"Excluding that event gives {dep('clean')} ppm ({c['clean']['snr']}σ), {loc('sensitivity')} and Rp = {size(r['clean'])} R⊕. "
        f"High-resolution transit imaging is required to distinguish the target from {len(neighbors())} capable Gaia neighbors within 30″. "
        f"{n} quiet Gaia DR4 RV epochs give K = {K:.2f} ± {sK:.2f} km/s, DR4 RUWE = {G['ruwe']:.2f}.")
    wide=E['apertures']['2.8']['drop_s95_anomaly']
    return dict(wide_clean=f"{wide['ppm']:,} ± {wide['err']}",**r,**r['secondary'],disclosure=disclosure,ep=r['errors'][1]*1e-6,et=r['errors'][0]/1440,eb=r['errors'][3],ek=r['errors'][2],
        hunt=P,origin=T,width=d*24,odd=dep('odd'),even=dep('even'),full=dep('hunt_all'),s95=dep('s95_clean'),
        ra=G['ra'],dec=G['dec'],source=G['source_id'],table=table,sectors=sectors,cone=cone,total=len(r['events']),id=ID,
        dots='\n'.join('          - '+json.dumps([x,y,e]) for x,y,m,e in r['points']),
        line='\n'.join('          - '+json.dumps([x,m]) for x,y,m,e in r['points']))

def documents(r):
    f=facts(r)
    read=lambda n:(root/n).read_text(encoding='utf-8').format(**f)
    meta=dict(title='TIC 309149950.01 | Independent recovery of a {p:.6f}-day transit candidate'.format(**f),
        creators=[dict(name='Prakash, Saurabh',affiliation='Independent Researcher')],
        description=f['disclosure']+' Reduced photometry, Gaia velocities, model diagnostics and 2027 forecasts by Saurabh Prakash (Independent Researcher, GitHub @lightninGod100).',
        upload_type='dataset',keywords=['TESS','Gaia','transit photometry','exoplanet candidate','TIC 309149950'])
    return {'summary.md':read('finding.tpl'),'notes.md':read('notes.tpl'),'metadata.json':json.dumps(meta,ensure_ascii=False,indent=2)+'\n',
        'README.md':read('readme.tpl'),'forecast.csv':'cycle,bjd_tdb,sigma_min\n'+''.join(f'{i},{t:.7f},{e:.3f}\n' for i,t,e in r['events']),
        'results.json':json.dumps(r,indent=2)+'\n'}
