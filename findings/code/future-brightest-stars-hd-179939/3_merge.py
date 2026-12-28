# one row per star with the best distance, motion and speed; the choices are listed at the end of each block
from lib import *; import glob
from scipy.spatial import cKDTree
v=lambda r,x:np.stack([np.cos(np.radians(x))*np.cos(np.radians(r)),np.cos(np.radians(x))*np.sin(np.radians(r)),np.sin(np.radians(x))],-1)
rg=lambda pat:pd.concat([pd.read_csv(f,dtype={'source_id':str}) for f in sorted(glob.glob(pat))]).drop_duplicates('source_id').reset_index(drop=True)
C,Gs=rg('raw/c*.csv'),rg('raw/g*.csv'); h=pd.read_csv('hipcand.csv')
hp=rd('hip',['HIP','Vmag','B-V']); h=h.merge(hp[['HIP','SpType']],on='HIP',how='left')
L=cKDTree(v(C.ra.values,C.dec.values)).query_ball_point(v(h.r4.values,h.d4.values),3/206265); k=[min(l,key=lambda i:C.phot_g_mean_mag[i]) if l else -1 for l in L]
for c in C.columns: h['g_'+c]=[C[c][i] if i>=0 else None for i in k]
for c in C.columns[1:]: h['g_'+c]=pd.to_numeric(h['g_'+c])
H=rd('hgca',['HIP','pmRAhg','pmDEhg','e_pmRAhg','e_pmDEhg','chi2']); h=h.merge(H,on='HIP',how='left')
h=h.merge(rd('gont',['HIP','RV','e_RV']).drop_duplicates('HIP').rename(columns={'RV':'RVg','e_RV':'e_RVg'})[['HIP','RVg','e_RVg']],on='HIP',how='left').merge(rd('crv2',['HIP','RV','e_RV']).dropna(subset=['HIP']).drop_duplicates('HIP').rename(columns={'RV':'RVc','e_RV':'e_RVc'})[['HIP','RVc','e_RVc']],on='HIP',how='left')
ids=rd('ids',['HD','HIP','HR']).dropna(subset=['HIP']).drop_duplicates('HIP'); ids['nm']=(ids.Bayer+' '+ids.Cst).str.strip(); b=rd('bsc',['HR','HD','RadVel']); h=h.merge(ids[['HIP','nm','HR','HD']],on='HIP',how='left').merge(b[['HR','RadVel','Name']].dropna(subset=['HR']).drop_duplicates('HR'),on='HR',how='left')
eg=np.hypot(h.g_parallax_error*np.maximum(h.g_ruwe.fillna(9),1),.02); good=h.g_parallax.notna()&(eg<h.e_Plx)&(h.g_phot_g_mean_mag>3)&((h.g_phot_g_mean_mag-h.Vmag).abs()<1.5)
h['P'],h['eP'],h['psrc']=np.where(good,h.g_parallax,h.Plx),np.where(good,eg,h.e_Plx),np.where(good,'Gaia DR4','Hipparcos')
lr=h.pmRAhg.notna(); h['A'],h['D']=h.pmRAhg.where(lr,h.pmRA),h.pmDEhg.where(lr,h.pmDE); h['eA'],h['eD']=np.hypot(np.where(lr,h.e_pmRAhg,h.e_pmRA),.03),np.hypot(np.where(lr,h.e_pmDEhg,h.e_pmDE),.03)
gv=h.g_radial_velocity.notna()&(h.g_radial_velocity_error<3)&good
h['V']=h.g_radial_velocity.where(gv,h.RV).fillna(h.RVg).fillna(h.RVc).fillna(h.g_radial_velocity).fillna(h.RadVel); h['eV']=h.g_radial_velocity_error.where(gv,h.e_RV).fillna(h.e_RVg).fillna(h.e_RVc).fillna(h.g_radial_velocity_error).fillna(5.); h['vsrc']=np.where(gv,'Gaia DR4','older')
h['m']=h.Vmag; h['name']=np.where(h.nm.notna()&(h.nm!=''),h.nm,'HIP '+h.HIP.astype(str)); h['ra0'],h['de0']=h.RArad,h.DErad; h['src']=h.g_source_id
g=Gs[~Gs.source_id.isin(set(h.src.dropna()))].copy(); x=g.bp_rp.fillna(.8); g['m']=g.phot_g_mean_mag+.02704-.01424*x+.2156*x**2-.01426*x**3
g=g.rename(columns=dict(ra='ra0',dec='de0',parallax='P',pmra='A',pmdec='D',pmra_error='eA',pmdec_error='eD',radial_velocity='V',radial_velocity_error='eV')); r=np.maximum(g.ruwe,1); g['eP']=g.parallax_error*r; g['eA']*=r; g['eD']*=r; g['name']='Gaia '+g.source_id; g['src']=g.source_id; g['psrc']=g['vsrc']='Gaia DR4'; g['HIP']=np.nan; g['bv']=x
for c in ('ruwe','rv_nb_transits','rv_expected_sig_to_noise'): h[c]=h['g_'+c]
h['B-V']=h['B-V']; K=['name','HIP','src','SpType','m','B-V','bv','P','eP','psrc','ra0','de0','A','eA','D','eD','V','eV','vsrc','RV','RVg','RVc','RadVel','g_radial_velocity','g_radial_velocity_error','ruwe','rv_nb_transits','rv_expected_sig_to_noise','chi2']
a=pd.concat([h,g]).reindex(columns=K).reset_index(drop=True); a=a[a.V.notna()&(a.P>0.5)&(a.P/a.eP>4)]
vt2=22.472*(a.A**2+a.D**2)/a.P**2; a['vt']=np.sqrt(vt2); a['pk']=a.m-2.5*np.log10(1+a.V**2/vt2); a['t']=-977.8/a.P*a.V/(a.V**2+vt2); a['dmin']=1000/a.P*a.vt/np.sqrt(vt2+a.V**2); a['d']=1000/a.P
a.to_csv('all.csv',index=False); print('stars',len(a)); s=a[(a.pk<.2)&(a.t.abs()<6)].sort_values('t'); print(len(s)); pd.set_option('display.width',260)
print(s[['name','SpType','m','d','eP','P','psrc','vt','V','eV','vsrc','RV','RVg','RVc','RadVel','ruwe','rv_nb_transits','rv_expected_sig_to_noise','pk','t','dmin']].round(2).to_string(index=False))
