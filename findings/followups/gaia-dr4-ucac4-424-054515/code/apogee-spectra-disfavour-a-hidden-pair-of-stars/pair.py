"""Hidden pairs that the entry leaves open, with random inner orbits seen on the five real APOGEE dates, added to the combined spectrum of control giants.
Two marks per spectrum: strongest signal within 22 km/s of the giant, and strongest signal beyond."""
import os;os.environ['KIND']='giant'
from so import *;from multiprocessing import Pool
JD=np.array([2455965.871,2456407.616,2456643.998,2456644.998,2456654.005]);SN=np.array([97.4,98.5,70.6,94.6,101.9]);REL=np.array([-10.1,4.4,8.7,8.7,8.5]);W=SN**2/np.sum(SN**2)
MH={.95:3.55,.85:3.95,.725:4.27,.675:4.57,.7:4.40,.6:5.1,.5:5.85,.48:5.98};TT={.95:'T5600',.85:'T5200',.725:'T4400',.7:'T4400',.675:'T4400',.6:'T4000',.5:'T3700',.48:'T3700'};G=10.192-10.172;sh=lambda m:10**(-.4*(MH[m]-G))
PAIRS={'0.725+0.725':(.725,.725),'0.85+0.60':(.85,.6),'0.95+0.50':(.95,.5),'0.675+0.675':(.675,.675),'0.85+WD 0.60':(.85,-.6),'0.70+WD 0.75':(.7,-.75),'0.60+WD 0.85':(.6,-.85),'0.50+WD 0.95':(.5,-.95)}
inn=abs(SH*KMS)<22
def marks(z):return z[:,inn].max(),z[:,~inn].max()
P=pd.read_csv('peaks_giant.csv')
def job(i):
    st=Star(i);f,z=st.search(R[i]);o=[(S['set'][i],S.apogee_id[i],'none',0,0,*marks(z))];Rn=np.random.default_rng(i)
    if S['set'][i]=='target' or i%4==0:
        for nm,(a,b) in PAIRS.items():
            for _ in range(24):
                p=10**Rn.uniform(0,2.7);ci=Rn.uniform(0,1);tot=a+abs(b);vt=29.785*(tot*365.25/p)**(1/3)*np.sqrt(1-ci*ci);ph=np.sin(2*np.pi*(JD/p+Rn.uniform()));y=np.zeros(N);l=0
                for m,s,ot in((a,1,abs(b)),(b,-1,a)):
                    if m<0:continue
                    F=sh(m);l+=F
                    for w,v in zip(W,REL+s*vt*ot/tot*ph):y+=w*F*np.roll(T[TT[m]],int(round(v/KMS)))
                q=np.where(OK,(O[i]+y)/(1+l)-M[i],0);f,z=st.search(hp(np.clip(q,-.15,.15)));o.append((S['set'][i],S.apogee_id[i],nm,round(p,2),round(vt,1),*marks(z)))
    return o
if __name__=='__main__':
    print({m:'%.2f%%'%(100*sh(m)) for m in MH})
    with Pool(8) as p:d=pd.DataFrame(sum(p.map(job,range(len(S)),1),[]),columns='set id pair P vt zin zout'.split())
    d.to_csv(f'pair_{ABS}.csv',index=False);c=d[d.pair=='none'];print('no fake: controls inner',c[c.set=='control'].zin.describe(percentiles=[.5,.9,.95]).round(1).to_dict());print('outer',c[c.set=='control'].zout.describe(percentiles=[.5,.9,.95]).round(1).to_dict());print(c[c.set=='target'])
    a,b=c[c.set=='control'].zin.max(),c[c.set=='control'].zout.quantile(.97)
    d['hit']=(d.zin>a)|(d.zout>b);print('levels',a,b);print(d[d.pair!='none'].groupby(['set','pair']).hit.agg(['mean','size']));x=d[d.pair!='none'];0 and print(x.groupby(['pair',pd.cut(x.P,[1,5,20,100,500])],observed=True).hit.mean().unstack().round(2));print(x.groupby('pair')[['zin','zout']].median())
