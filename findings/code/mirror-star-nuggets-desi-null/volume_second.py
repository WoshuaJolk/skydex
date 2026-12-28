"""Second volume estimate, a check on volume.py: no footprint map, every Gaia star north of declination -30 counts, 6-degree sky cells of equal area. Adds its columns to the limits table.
volume_second.py <limits_first.csv from volume.py> <limits.csv> <scores.parquet ...>"""
import numpy as np,pandas as pd,sys
g=pd.concat([pd.read_csv(f'data/gaia_{n}.csv') for n in('near','mid','far')],ignore_index=True).drop_duplicates('source_id'); g['c']=g.phot_bp_mean_mag-g.phot_rp_mean_mag; g['mg']=g.phot_g_mean_mag+5*np.log10(g.parallax/100)
wdc=lambda c,M:(M>5)&(M>5.93+5.047*c)&(M>6*c**3-21.77*c**2+27.91*c+.897)
D=pd.concat([pd.read_parquet(f,columns=['tid','sn']) for f in sys.argv[3:]]).groupby('tid').sn.max(); s=pd.read_parquet('data/sample.parquet',columns=['targetid','g_source_id']).drop_duplicates('targetid'); s['sn']=s.targetid.map(D); g['sn']=g.source_id.map(s.groupby('g_source_id').sn.max()).fillna(0)
r=np.radians; ra,de=r(g.ra),r(g.dec); sb=np.sin(de)*np.sin(r(27.12825))+np.cos(de)*np.cos(r(27.12825))*np.cos(ra-r(192.85948)); g['b']=np.degrees(np.arcsin(sb))
g['cell']=np.floor(g.ra/6).astype(int)*1000+np.floor((np.sin(de)+1)/2*40).astype(int); g['in']=wdc(g.c,g.mg); cb=g.groupby('cell').b.median()
SG=([5,15,17,18,19,20,20.7,21],[.025,.025,.07,.13,.25,.5,1.0,1.3]); sig=lambda G:np.exp(np.interp(G,SG[0],np.log(SG[1])))
g=g[g.parallax_error<1.5*sig(g.phot_g_mean_mag)].copy(); g['gb']=np.floor(g.phot_g_mean_mag*2)/2; n=g.groupby(['in','gb']).size(); dd=np.geomspace(3,2500,240); dV=.75*4*np.pi*dd**2*np.gradient(dd)   # declination above -30 is 75% of the sky
R=pd.read_csv('recovery_models.csv'); R=R[R.planted>=5]; o=pd.read_csv(sys.argv[1]); U=[];Z=[]
for m in o.itertuples():
    k=R[(R.M_G-m.M_G).abs()+(R.bp_rp-m.bp_rp).abs()<.0015]; w=bool(m.in_desi_white_dwarf_cut); q=g[g['in']==w]; e=pd.Series(np.interp(q.sn,k.sn_median,k.recovered/k.planted,left=0),index=q.index).groupby([q.gb,q.cell]).mean()
    G=m.M_G+5*np.log10(dd/10); V=Vd=0.
    for i in np.where((G<20.9)&(G>8)&(1000/dd/sig(G)>5))[0]:
        b=np.floor(G[i]*2)/2
        if n.get((w,b),0)<30: continue
        x=e.loc[b]; V+=dV[i]*x.mean(); Vd+=dV[i]*(x*np.exp(-abs(dd[i]*np.sin(r(cb.reindex(x.index))))/300)).mean()
    ok=np.isfinite(m.limit_uniform); U.append(3/V if ok else np.nan); Z.append(3/Vd if ok else np.nan)
o['limit_uniform_second']=U; o['limit_disc300_second']=Z; o.to_csv(sys.argv[2],index=False)
print('second / first, uniform:',(o.limit_uniform_second/o.limit_uniform).describe()[['min','50%','max']].round(3).tolist(),'disc:',(o.limit_disc300_second/o.limit_disc300).describe()[['min','50%','max']].round(3).tolist())
