from analysis import *
import yaml
from datetime import date,timedelta
ID='tic-336601627-01'
G=E['gaia'][0]
D3=E['dr3']
def field():
    return np.array([[(a['ra']-G['ra'])*3600*np.cos(np.deg2rad(G['dec'])),(a['dec']-G['dec'])*3600,a['phot_g_mean_mag']] for a in E['gaia']])
def facts(r):
    c=r['checks']
    dep=lambda i:f"{c[i]['ppm']} ± {c[i]['err']}"
    u=c['109']
    uc=r['s109_clean']
    uo=r['s109_outlier']
    rv=pd.read_csv(root/'rv.csv')
    v=rv[rv.rv_validity_flag].radial_velocity
    runs=E['tric']['runs']
    fp=[x['FPP'] for x in runs]
    nf=[x['NFPP'] for x in runs]
    loc=E['location']
    east,north=loc['dip_EN']
    se,sn=loc['err']
    sec=r['secondary']
    fields=field()
    dists=np.hypot(*fields[1:,:2].T)
    ni=int(np.argmin(dists))
    nearest=float(dists[ni])
    nb_g=float(fields[ni+1,2])
    points=r['points']
    err=r['errors']
    a=E['inputs']
    epoch=date(2027,1,1)
    table='\n'.join(f"| {epoch+timedelta(days=int(t-2461406.5))} | {i} | {t:.6f} | {e:.1f} |" for i,t,e in r['events'][::42])
    sectors='\n'.join([f"| {i} | {dep(i)} | {c[i]['ntr']} |" for i in c if i.isdigit()] + [f"| 109 (excl. Cycle 1966) | {uc['ppm']} ± {uc['err']} | {uc['ntr']} |"])
    joint_rp=r['k']*R*109.076
    joint_rp_err=joint_rp*np.hypot(err[2]/r['k'],float(star['srad_e'])/R)
    joint_clean=r['k_clean']*R*109.076
    return dict(**r,depth=round(Q['dep']),hunt_all=dep('hunt_all'),size=np.sqrt(Q['dep']*1e-6)*R*109.076,
        joint=joint_rp,joint_err=joint_rp_err,joint_clean=joint_clean,ep=err[1]*1e-6,et=err[0]/1440,eb=err[3],ek=err[2],
        hunt=P,origin=T,width=d*24,hold=dep('109'),sig=u['ppm']/u['err'],raw=u['snr'],count=u['ntr'],
        hold_clean=f"{uc['ppm']} ± {uc['err']}",sig_clean=uc['snr'],count_clean=uc['ntr'],
        hold_out=f"{uo['ppm']} ± {uo['err']}",
        odd=dep('odd'),even=dep('even'),half=f"{sec['half_ppm']} ± {sec['half_err']}",
        half_base=f"{sec['half_base_ppm']} ± {sec['half_base_err']}",half_base_snr=sec['half_base_snr'],
        peak=sec['max_snr'],phase=sec['max_phase'],
        fpp=np.mean(fp),sf=np.std(fp,ddof=1),nfpp=np.mean(nf),ns=np.std(nf,ddof=1),runs=len(fp),draw=E['tric']['N'],
        mass=a['mass'],td=a['dep']*1e6,stp=np.mean([x['scen'][str(a['tic'])+'|STP'] for x in runs]),
        east=east,north=north,se=se,sn=sn,near=nearest,nb_g=nb_g,g=G['phot_g_mean_mag'],source=G['source_id'],ra=G['ra'],dec=G['dec'],
        ruwe=G['ruwe'],dr3=D3['ruwe'],flag=D3['non_single_star'],rv=G['radial_velocity'],erv=G['radial_velocity_error'],
        nv=len(v),scatter=v.std(),med=rv.radial_velocity_error.median(),teff=star['teff'],R=R,M=M,re=float(star['srad_e']),
        table=table,sectors=sectors,total=len(r['events']),id=ID,
        dots='\n'.join('          - '+json.dumps([x,y,e]) for x,y,m,e in points),
        line='\n'.join('          - '+json.dumps([x,m]) for x,y,m,e in points))

def documents(r):
    f=facts(r)
    read=lambda n:(root/n).read_text(encoding='utf-8-sig').format(**f)
    md=read('finding.tpl')
    notes=read('notes.tpl')
    desc=(
        f"Likely Planet, NOT statistically validated (TRICERATOPS FPP = {f['fpp']:.4f} ± {f['sf']:.4f}, NFPP = {f['nfpp']:.3f} without a contrast curve; validation requires FPP < 0.015 and high-resolution imaging). "
        f"TIC 336601627.01 is a {f['joint']:.2f} ± {f['joint_err']:.2f} R⊕ ({f['joint_clean']:.2f} R⊕ excluding S109 Cycle 1966) super-Earth candidate orbiting a bright K dwarf every {f['p']:.7f} d across TESS-SPOC Sectors 4, 31, 70, and 71 plus unseen Sector 109. "
        f"Because no SPOC light curve exists for Sector 109, S109 was extracted via custom 2-px TESSCut photometry without crowding correction for the G = {f['nb_g']:.2f} neighbor {f['near']:.1f}″ away (TIC contamination ratio 0.39; ruled out as the transit source by 5-sector difference images). "
        f"At the fixed hunt ephemeris, S109 measures {f['hold']} ppm ({f['raw']:.1f}σ, {f['count']} events; χ² = {f['chi']:.2f}), or {f['hold_clean']} ppm ({f['sig_clean']:.1f}σ, {f['count_clean']} events; χ² = {f['chi_clean']:.2f}) excluding discrepant Cycle 1966 ({f['hold_out']} ppm). "
        f"Includes reduced light curves, Gaia DR4 velocities, TRICERATOPS runs, 2027 forecast, figures, and offline verification script."
    )
    meta=dict(title='TIC 336601627.01 | A {p:.7f}-day super-Earth candidate in five TESS sectors'.format(**f),
        creators=[dict(name='Prakash, Saurabh',affiliation='Independent Researcher')],description=desc,
        upload_type='dataset',keywords=['TESS','Gaia','transit photometry','exoplanet candidate','TIC 336601627'])
    return {'summary.md':md,'notes.md':notes,'metadata.json':json.dumps(meta,ensure_ascii=False,indent=2)+'\n',
        'README.md':read('readme.tpl'),'forecast.csv':'cycle,bjd_tdb,sigma_min\n'+''.join(f'{i},{t:.7f},{e:.3f}\n' for i,t,e in r['events']),
        'results.json':json.dumps(r,indent=2)+'\n'}

