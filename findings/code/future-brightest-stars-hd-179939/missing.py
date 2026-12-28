# how many title-holders could hide among stars whose speed nobody has measured? uses Gaia DR4 distances and motions where they exist
import pandas as pd,numpy as np,glob; from scipy.spatial import cKDTree
a=pd.read_csv('all.csv'); h=pd.read_csv('hipcand.csv'); h=h[~h.HIP.isin(a.HIP.dropna())].reset_index(drop=True)
C=pd.concat([pd.read_csv(f) for f in glob.glob('raw/c*.csv')]).drop_duplicates('source_id').reset_index(drop=True); v=lambda r,x:np.stack([np.cos(np.radians(x))*np.cos(np.radians(r)),np.cos(np.radians(x))*np.sin(np.radians(r)),np.sin(np.radians(x))],-1)
L=cKDTree(v(C.ra.values,C.dec.values)).query_ball_point(v(h.r4.values,h.d4.values),3/206265); k=[min(l,key=lambda i:C.phot_g_mean_mag[i]) if l else -1 for l in L]
for c in ('parallax','parallax_error','pmra','pmdec','ruwe','phot_g_mean_mag','radial_velocity'): h[c]=[C[c][i] if i>=0 else np.nan for i in k]
P=h.parallax.fillna(h.Plx); A=h.pmra.fillna(h.pmRA); D=h.pmdec.fillna(h.pmDE); eP=(h.parallax_error*np.maximum(h.ruwe,1)).fillna(h.e_Plx); ok=(P/eP>4)&(P>.5); h,P,A,D=h[ok],P[ok],A[ok],D[ok]; vt=4.74047*np.hypot(A,D)/P; rng=np.random.default_rng(1); R=[]
for _ in range(1000):
    V=rng.normal(0,25,len(h)); pk=h.Vmag-2.5*np.log10(1+V**2/vt**2); t=977.8/P*np.abs(V)/(V**2+vt**2); R.append(((pk<-.5)&(t<5)).values)
h['c']=np.mean(R,0); h['vt']=vt; print('no measured speed:',len(h),'| expected number reaching -0.5 within 5 million years: %.2f'%h.c.sum()); print(h.sort_values('c',ascending=False).head(6)[['HIP','Vmag','Plx','parallax','pmra','pmdec','vt','ruwe','c']].round(2).to_string())
