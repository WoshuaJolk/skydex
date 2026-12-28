"""Same test on binaries whose companions must be faint: does the ratio come out as 1 (minus the little light of a small star)?"""
import pandas as pd,numpy as np,glob
from light import MG
D=pd.concat([pd.read_csv(f) for f in sorted(glob.glob('as?.csv'))]).drop_duplicates('source_id');D=D[D.gof.abs()<5].copy();P=D.period/365.25;ii=np.radians(D.inc)
D['a1']=D.k*D.period*86400*np.sqrt(1-D.e**2)/(2*np.pi)/1.495979e8/np.sin(ii);D['er']=np.sqrt((D.ek/D.k)**2+(D.ea0/D.a0)**2+(D.epar/D.parallax)**2+(np.radians(D.einc)/np.tan(ii))**2+(D.e*D.ee/(1-D.e**2))**2)
D['M']=D.m1.fillna(1.3).clip(.7,2.2);f=D.a1**3/P**2;m=np.full(len(D),1.)
for _ in range(80):m=(f*(D.M+m)**2)**(1/3)
D['q2']=m;D['Mg']=D.gm-D.ag.fillna(.1)+5*np.log10((D.parallax-D.pb)/100);D['raw']=D.a0/D.parallax/D.a1;D['cor']=D.a0/(D.parallax-D.pb)/D.a1
l=10**(-.4*(MG(D.q2)-D.Mg));D['l']=l;D['exp']=1-l/(1+l)*(D.M+D.q2)/D.q2   # expected ratio if the companion is one normal star
D.to_csv('ctl_all.csv',index=False);e=lambda v:1.4826*(v-v.median()).abs().median()/max(len(v),1)**.5*1.25
C=D[(D.er<.08)&(D.period<1500)];print('binaries',len(D),'good',len(C))
for nm,z in(('faint companions, 0.2-0.55 Suns',C[(C.q2>.2)&(C.q2<.55)]),('white dwarf range 0.55-0.75',C[(C.q2>.55)&(C.q2<.75)])):
    for lo,hi in((.6,1.2),(1.2,1.7),(1.7,2.4),(2.4,3.5),(3.5,5),(.6,3.5)):
        w=z[(z.parallax>=lo)&(z.parallax<hi)&(z.Mg<4)]
        if len(w)>4:print(nm,'parallax %.1f-%.1f n %d raw %.4f+-%.4f offset %.4f+-%.4f expected with starlight %.4f; share of ratios below 0.93: %.2f; scatter/err %.2f'%(lo,hi,len(w),w.raw.median(),e(w.raw),w.cor.median(),e(w.cor),w.exp.median(),(w.cor<.93).mean(),1.4826*((w.cor-w.exp)/w.er).sub(((w.cor-w.exp)/w.er).median()).abs().median()))
