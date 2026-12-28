"""Selection of emission stars from ha.py outputs, with the nebular test, and a matched control list. usage: sel_ha.py <out parquet of ha.py> <out.parquet>"""
import sys,numpy as np,pandas as pd
def neb(O,z):
    vg=z['vg']; R=np.nan_to_num(z['Y']-z['P']); V=np.where(z['V']<8,z['V'],np.nan); v=O.VRAD.fillna(0).values if 'vz' not in O else O.vz.values; a=np.abs(vg[None]-(945-v[:,None]))<170; h=np.abs(vg[None]-(-v[:,None]))<170
    n=(R*a).sum(1)*2; s=np.sqrt(np.nansum(np.where(a,V,0),1))*2; return n,n/s,(R*h).sum(1)*2
def load(f):
    O=pd.read_parquet(f).reset_index(drop=True); z=np.load(f.replace('.parquet','.npz')); O['EN'],O['zN'],O['Eh']=neb(O,z); O['bad']=(O.FEH<=-3.5)|(O.VRAD.abs()>=590)|~np.isfinite(O.Z); O['nebular']=((O.zN>4)&(O.EN>.12*O.E))|((O.zSII1>4)&(O.zSII2>2.5)); O['em']=(~O.bad)&(O.Z>5)&(O.E>.5)&(O.Ec>.5)&~O.nebular; O['neg']=(~O.bad)&(O.Z<-5)&(O.E<-.5); return O
if __name__=='__main__':
    O=load(sys.argv[1]); print(O[~O.bad].groupby('grp').agg(n=('em','size'),stars=('TARGETID','nunique'),em=('em','sum'),neg=('neg','sum'),nebular=('nebular',lambda x: (x&(O.Z[x.index]>5)).sum())).to_string()); O.to_parquet(sys.argv[2])
