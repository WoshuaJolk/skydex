"""Volume searched and 95% density limit for each model, with that model's own recovery.
volume.py <scores.parquet ...>  Uniform density and a disc with a 300 pc scale height come from the same sum."""
import numpy as np,pandas as pd,sys,json
from astropy_healpix import HEALPix
import astropy.units as u
H=HEALPix(64,order='nested'); p5=pd.read_parquet('data/desi.parquet',columns=['target_ra','target_dec']); cn=np.bincount(H.lonlat_to_healpix(p5.target_ra.to_numpy()*u.deg,p5.target_dec.to_numpy()*u.deg),minlength=H.npix); FP=cn>=20; share=FP.mean(); print('footprint %.0f deg2, share of sky %.3f'%(share*41253,share)); del p5
g=pd.concat([pd.read_csv(f'data/gaia_{n}.csv') for n in('near','mid','far')],ignore_index=True).drop_duplicates('source_id'); g['c']=g.phot_bp_mean_mag-g.phot_rp_mean_mag; g['mg']=g.phot_g_mean_mag+5*np.log10(g.parallax/100); g=g[FP[H.lonlat_to_healpix(g.ra.to_numpy()*u.deg,g.dec.to_numpy()*u.deg)]].reset_index(drop=True)
d=pd.concat([pd.read_parquet(f,columns=['tid','sn']) for f in sys.argv[1:]]).groupby('tid').sn.max(); s=pd.read_parquet('data/sample.parquet',columns=['targetid','g_source_id']).drop_duplicates('targetid'); s['sn']=s.targetid.map(d); g['sn']=g.source_id.map(s.groupby('g_source_id').sn.max()).fillna(0)
print('Gaia stars in the box and footprint',len(g),'with a scored spectrum',int((g.sn>0).sum()))
wdc=lambda c,M:(M>5)&(M>5.93+5.047*c)&(M>6*c**3-21.77*c**2+27.91*c+.897)   # DESI's white dwarf targets, Cooper et al. 2023
SG=([5,15,17,18,19,20,20.7,21],[.025,.025,.07,.13,.25,.5,1.0,1.3]); sig=lambda G:np.exp(np.interp(G,SG[0],np.log(SG[1])))   # Gaia DR3 parallax error of an ordinary star
H16=HEALPix(16,order='nested'); g=g[g.parallax_error<1.5*sig(g.phot_g_mean_mag)].copy(); g['p']=H16.lonlat_to_healpix(g.ra.to_numpy()*u.deg,g.dec.to_numpy()*u.deg); g['b']=np.floor(g.phot_g_mean_mag*2)/2; g['in']=wdc(g.c,g.mg)
lo,la=H16.healpix_to_lonlat(np.arange(H16.npix)); SB=abs(np.sin(la.value)*np.sin(np.radians(27.12825))+np.cos(la.value)*np.cos(np.radians(27.12825))*np.cos(lo.value-np.radians(192.85948)))   # |sin b| of each sky cell
C={}
for w in(True,False):
    for b,q in g[g['in']==w].groupby('b'):
        if len(q)>=30: cells,k=np.unique(q.p,return_inverse=True); C[w,b]=(q.sn.to_numpy(),k,np.bincount(k),SB[cells])
dd=np.geomspace(3,2500,240); dV=share*4*np.pi*dd**2*np.gradient(dd)
def volumes(MG,col,sn,rec):
    G=MG+5*np.log10(dd/10); ok=(G<20.9)&(G>8)&(1000/dd/sig(G)>5); w=bool(wdc(col,MG)); V=Vd=0.; E={}
    for i in np.where(ok)[0]:
        b=np.floor(G[i]*2)/2
        if (w,b) not in C: continue
        x,k,n,sb=C[w,b]
        if b not in E: E[b]=np.bincount(k,np.interp(x,sn,rec,left=0))/n   # recovered share in each sky cell
        V+=dV[i]*E[b].mean(); Vd+=dV[i]*(E[b]*np.exp(-dd[i]*sb/300)).mean()
    return V,Vd,w
if __name__=='__main__':
    M=[m for m in json.load(open('data/models_all.json')) if m['MG']<15]; R=pd.read_csv('recovery_models.csv'); O=[]
    for (MG,col),r in R.groupby(['M_G','bp_rp']):
        m=min(M,key=lambda m:abs(m['MG']-MG)+abs(m['col']-col)); k=r[r.planted>=5]; V,Vd,w=volumes(m['MG'],m['col'],k.sn_median,k.recovered/k.planted); h=r[r.sn_from>=5]; rec=h.recovered.sum()/h.planted.sum(); bad=rec<.1   # a model that is almost never found gets no limit
        O.append(dict(core_density_solar=m['rho'],xi=m['xi'],nugget_mass_g=m['mass'],M_G=MG,bp_rp=col,in_desi_white_dwarf_cut=w,recovered_above_sn5=round(rec,3),volume_pc3=V,limit_uniform=np.nan if bad else 3/V,limit_disc300=np.nan if bad else 3/Vd))
    o=pd.DataFrame(O); o.to_csv('out/limits_first.csv',index=False); print(o.to_string())
