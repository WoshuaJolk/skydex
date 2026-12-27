"""Halo or disk with parallax-corrected distances. Prior: colour relation shifted by the group value of lum.py (emission -1.7, others -.7 mag; scatter .6), times the Gaia DR4 parallax where fetched (data/gaia4.csv), 200 draws per star. halo: speed against the disk rotation over 180 km/s in 95 per cent of the draws. disk: under 120 in 50 per cent and |z| median under 2. Both groups are also run with the SAME shift (-.7) as a check. usage: kin3.py <parquet> <out.csv>"""
import sys,numpy as np,pandas as pd,astropy.units as u,astropy.coordinates as C
O=pd.read_parquet(sys.argv[1]); O=O[~O.bad&(O.grp=='BS')].sort_values('Z',ascending=False).drop_duplicates('TARGETID').copy()
if 'f_PMRA' not in O: q=pd.concat([pd.read_parquet(f'data/list{k}.parquet',columns=['TARGETID','f_PMRA','f_PMDEC','f_EBV']) for k in (0,1,2)]).drop_duplicates('TARGETID'); O=O.merge(q,on='TARGETID',how='left')
O=O[O.f_PMRA.notna()&O.VRAD.notna()].reset_index(drop=True); eb=(O['f_EBV'] if 'f_EBV' in O else O.EBV).clip(0,1); g0=(O.g_PHOT_G_MEAN_MAG-2.5*eb).values; MG=(3.108+5.495*(.9*(O.g_BP_RP-1.3*eb)-.25)).clip(1.8,3.8).fillna(3.).values
G=pd.read_csv('data/gaia4.csv').drop_duplicates('source_id').set_index('source_id'); sid=O.g_SOURCE_ID.fillna(0).astype('int64'); p=sid.map(G.parallax).values+.03; pe=sid.map(G.parallax_error).values; rng=np.random.default_rng(5); n=200
def run(sh):
    d=rng.normal(MG[:,None]+sh[:,None],.6,(len(O),n)); D=10**((g0[:,None]-d+5)/5)/1000; w=np.where(np.isfinite(p)[:,None],np.exp(-.5*((p[:,None]-1/D)/np.where(np.isfinite(pe),pe,1)[:,None])**2),1.)+1e-300; w/=w.sum(1,keepdims=True); cw=w.cumsum(1); k=(rng.random((len(O),n))[:,:,None]>cw[:,None,:]).sum(2).clip(0,n-1) if len(O)<3000 else None
    if k is None: k=np.stack([rng.choice(n,n,p=x) for x in w])
    D=np.take_along_axis(D,k,1); r=lambda c: np.repeat(np.asarray(c,float)[:,None],n,1); c=C.SkyCoord(r(O.TARGET_RA)*u.deg,r(O.TARGET_DEC)*u.deg,distance=np.clip(D,.05,150)*u.kpc,pm_ra_cosdec=r(O.f_PMRA)*u.mas/u.yr,pm_dec=r(O.f_PMDEC)*u.mas/u.yr,radial_velocity=r(O.VRAD)*u.km/u.s).transform_to(C.Galactocentric()); R=np.hypot(c.x,c.y); vp=-((c.x*c.v_y-c.y*c.v_x)/R).to_value('km/s'); vR=((c.x*c.v_x+c.y*c.v_y)/R).to_value('km/s'); s=np.sqrt((vp-229)**2+vR**2+c.v_z.to_value('km/s')**2); return D,c.z.to_value('kpc'),vp,s
def rep(tag):
    print(tag,'| all',len(O),'halo %.3f disk %.3f'%(O.halo.mean(),O.disk.mean()));
    for nm,m in(('halo',O.halo),('between',~O.halo&~O.disk),('disk',O.disk)): print('   %s: stars %d, emission %d = %.2f %%'%(nm,m.sum(),(m&O.em).sum(),100*(m&O.em).sum()/max(m.sum(),1)))
for tag,sh in(('same shift for all (-.7)',np.full(len(O),-.7)),('group shifts',np.where(O.em,-1.7,-.7))):
    D,z,vp,s=run(sh); O['D']=np.median(D,1); O['D_s']=np.percentile(D,16,1); O['D_l']=np.percentile(D,84,1); O['zh']=np.median(z,1); O['vphi']=np.median(vp,1); O['vpec']=np.median(s,1); O['vpec_s']=np.percentile(s,5,1); O['halo']=O.vpec_s>180; O['disk']=(O.vpec<120)&(O.zh.abs()<2); rep(tag)
O['MGa']=MG; e=O[O.em]; print('emission: median distance %.1f kpc, |z| %.1f, vphi %.0f (others %.0f)'%(e.D.median(),e.zh.abs().median(),e.vphi.median(),O[~O.em].vphi.median())); O.to_csv(sys.argv[2],index=False)
