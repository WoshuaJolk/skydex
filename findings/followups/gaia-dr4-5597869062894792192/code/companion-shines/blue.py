"""Blue and near-ultraviolet light of the two giants against giants with the same spectrum; no parallax is used"""
import pandas as pd,numpy as np,glob,json
C=pd.read_csv('giants.csv');T=pd.read_csv('targets.csv');T['name']=T.source_id.astype(str).str[:4]
C=C[~C.source_id.isin(T.source_id)];C=C[(C.usn>12)&(C.ruwe<1.2)&(C.nss==0)].dropna(subset=['u','g_','i_','ks_m','j_m'])
def X(d,mode):
    red={'iK':d.i_-d.ks_m,'JK':d.j_m-d.ks_m,'rK':d.r_-d.ks_m,'zK':d.z_-d.ks_m}[mode];return np.c_[np.ones(len(d)),(d.teff-4700)/100,((d.teff-4700)/100)**2,d.logg-2,d.mh,red-2,(red-2)**2]
col={'u-g':lambda d:d.u-d.g_,'u-i':lambda d:d.u-d.i_,'g-i':lambda d:d.g_-d.i_,'u-r':lambda d:d.u-d.r_}
print('comparison giants',len(C));res={}
for mode in('iK','JK','zK'):
    for c in('u-g','u-i','g-i'):
        y=col[c](C).values;A=X(C,mode);k=np.ones(len(C),bool)
        for _ in range(8):
            p=np.linalg.lstsq(A[k],y[k],rcond=None)[0];r=y-A@p;s=1.4826*np.median(abs(r[k]-np.median(r[k])));k=abs(r)<4*s
        t=col[c](T).values-X(T,mode)@p;res[mode,c]=(r,s);print('dust from',mode,c,'scatter %.3f'%s,'|',', '.join('%s %.3f mag (%.1f sigma), bluer giants %d of %d'%(n,v,v/s,(r<=v).sum(),len(r)) for n,v in zip(T.name,t)))
# nearest in all parameters
for _,q in T.iterrows():
    E=lambda d:d.i_-d.ks_m;n=C[(abs(C.teff-q.teff)<60)&(abs(C.logg-q.logg)<.3)&(abs(C.mh-q.mh)<.12)&(abs(E(C)-(q.i_-q.ks_m))<.12)];v=(n.u-n.g_);w=n.u-n.i_
    print(q['name'],'closest twins',len(n),'u-g median %.2f scatter %.2f, star %.2f, bluer %d | u-i median %.2f scatter %.2f star %.2f, bluer %d'%(v.median(),1.4826*(v-v.median()).abs().median(),q.u-q.g_,(v<=q.u-q.g_).sum(),w.median(),1.4826*(w-w.median()).abs().median(),q.u-q.i_,(w<=q.u-q.i_).sum()))
