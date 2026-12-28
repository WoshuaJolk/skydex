"""HIP 11526: the faint-star groups that the entry leaves open, put into the combined spectrum of control stars and of the target. ABS=0 simple, ABS=8 also frees the bright star's own model."""
import os,sys;os.environ['KIND']='hip'
from so import *;from multiprocessing import Pool
JD=np.array([2458382.874,2458388.808,2458391.845,2458417.730,2458418.705,2458438.681]);SN=np.array([605,624,427,124,572,484.]);W=SN**2/np.sum(SN**2)
MH={.45:6.15,.37:6.6,.6:5.1,.5:5.85};TT={.45:'T3700',.37:'T3700',.6:'T4000',.5:'T3700'};G=7.780-5.654;sh=lambda m:10**(-.4*(MH[m]-G))
GR={'one 0.45':[(.45,0)],'one 0.60':[(.6,0)],'0.45+0.45':[(.45,.45)],'0.60+0.60':[(.6,.6)],'three pairs of 0.37':[(.37,.37)]*3}
if __name__=='__main__':
    print({m:'%.2f%%'%(100*sh(m)) for m in MH})
near=abs(SH*KMS)<=60
def marks(z):return z[:,near].max(),z[:,~near].max()
def job(i):
    st=Star(i);f,z=st.search(R[i]);o=[(S['set'][i],S.apogee_id[i],'none',0,*marks(z))];Rn=np.random.default_rng(i)
    if S['set'][i]=='target' or i%4==0:
        for nm,g in GR.items():
            for _ in range(24 if S['set'][i]=='target' else 10):
                y=np.zeros(N);l=0;out=Rn.uniform(-15,15);p=0
                for a,b in g:
                    p=10**Rn.uniform(0,2.7);ci=Rn.uniform();tot=a+b;vt=29.785*(tot*365.25/p)**(1/3)*np.sqrt(1-ci*ci);ph=np.sin(2*np.pi*(JD/p+Rn.uniform()))
                    for m,s,ot in((a,1,b),(b,-1,a)):
                        if m<=0:continue
                        F=sh(m);l+=F
                        for w,v in zip(W,out+(s*vt*ot/tot*ph if b else 0*ph)):y+=w*F*np.roll(T[TT[m]],int(round(v/KMS)))
                q=np.where(OK,(O[i]+y)/(1+l)-M[i],0);f,z=st.search(hp(np.clip(q,-.15,.15)));o.append((S['set'][i],S.apogee_id[i],nm,round(p,2),*marks(z)))
    return o
if __name__=='__main__':
    with Pool(4) as p:d=pd.DataFrame(sum(p.map(job,range(len(S)),1),[]),columns='set id grp P znear zfar'.split())
    d.to_csv(f'hpair_{ABS}.csv',index=False);c=d[d.grp=='none'];t=c[c.set=='target'].iloc[0];k=c[c.set=='control'];print('target',t.znear,t.zfar);print(k[['znear','zfar']].describe(percentiles=[.5,.8,.9]).round(1).T)
    x=d[d.grp!='none'];x=x.assign(quiet=(x.znear<=t.znear),over6=x.znear>6,over10=x.znear>10);print('controls quiet',(k.znear<=t.znear).mean().round(3));print(x.groupby(['grp','set'])[['quiet','over6','over10','znear']].agg('mean').round(2))
