"""Folded ASAS-SN (and ZTF) light: eclipses anywhere on the orbit; made-up phases give the noise"""
import numpy as np,pandas as pd,sys,os
def asn(f):
    d=pd.read_csv(f,comment='#');d=d[(d.aperture==d.aperture.min())&(d.flux_err>0)].copy();d['t']=d.bjd-2457000;d=d.dropna(subset=['flux']);d=d[d.flux_err<2*d.groupby('band').flux_err.transform('median')];o=[]
    for _,q in d.groupby(d.band+d.camera.astype(str)):
        q=q.sort_values('t');m=np.array([np.median(q.flux[(abs(q.t-a)<12)]) for a in q.t]);o.append(pd.DataFrame(dict(t=q.t,r=q.flux/m-1,e=q.flux_err/m)))
    x=pd.concat(o);return x[abs(x.r)<.35]
def ztf(f):
    d=pd.read_csv(f);d=d[d.catflags==0];o=[]
    for _,q in d.groupby(d.oid):
        if len(q)<40:continue
        F=10**(-.4*q.mag);m=np.array([np.median(F[(abs(q.hjd-a)<15)]) for a in q.hjd]);o.append(pd.DataFrame(dict(t=q.hjd-2457000,r=F/m-1,e=q.magerr)))
    return pd.concat(o)
if __name__=='__main__':
    for nm,a,z,T,P,w in(('435235950','as4.csv','ztf4.csv',2850.5608,725.4974/20,3.),('60649942','as6.csv','ztf6.csv',2799.6257,20.37054,2.7)):
        for s,g in(('ASAS-SN',lambda:asn(a)),('ZTF',lambda:ztf(z))):
            try:d=g()
            except Exception as E:print(nm,s,repr(E)[:80]);continue
            ph=((d.t-T)/P)%1;st=1.48*np.median(abs(d.r-d.r.median()));print(nm,s,len(d),'scatter %.4f'%st);B=[]
            for c in np.arange(0,1,w/24/P):
                k=abs((ph-c+.5)%1-.5)<w/24/P
                if k.sum()>4:v=d.r[k];v=v[abs(v-v.median())<4*st];B.append((c,v.mean(),st/np.sqrt(len(v)),len(v)))
            B=np.array(B);sg=B[:,1]/B[:,2];print('   dip phase: %.4f +- %.4f (%d)'%tuple(B[0,1:]),' lowest:',[(round(x[0],4),round(x[1],4),round(x[2],4),int(x[3])) for x in B[np.argsort(sg)[:5]]],'spread of significance %.2f, phases covered %d of %d'%(sg.std(),len(B),len(np.arange(0,1,w/24/P))))
