"""How often do ordinary binaries fool this test, and do the results survive other assumptions?"""
import pandas as pd,numpy as np
from light import N,S,M,RE,KE,MG
C=pd.read_csv('controls.csv');C=C[(C.er<.08)&(C.period.between(250,1500))&(C.parallax.between(.6,3.5))&(C.q2>.2)&(C.q2<.5)];z=((C.cor-C.exp)/C.er).values
print('controls',len(z),'share more than 2, 2.5, 3.3 errors low %.4f %.4f %.4f'%tuple((z<-t).mean() for t in(2,2.5,3.3)),'high %.4f %.4f %.4f'%tuple((z>t).mean() for t in(2,2.5,3.3)))
h=C.e>.5;print('eccentric controls e>0.5:',h.sum(),'median ratio %.3f (expected %.3f), share more than 3.3 low %.4f'%(C.cor[h].median(),C.exp[h].median(),(z[h.values]<-3.3).mean()))
g=np.random.default_rng(1);s=g.choice(z,(200000,7));print('seven random controls: summed chi2 of 24.6 or more in %.4f'%((s**2).sum(1)>=24.6).mean())
T=[(.922-1)/.068,(.924-1)/.044,(1.015-1)/.050,(.927-1)/.074,(.873-1)/.052,(.905-1)/.026,(.875-1)/.047];z1=((C.cor-1)/C.er).values;s1=g.choice(z1,(400000,7))
print('the seven stars, (ratio-1)/error:',np.round(T,1),'median %.2f; seven random controls have a median as low in %.5f; six of seven at -0.95 or lower in %.5f'%(np.median(T),(np.median(s1,1)<=np.median(T)).mean(),((s1<=-.95).sum(1)>=6).mean()))
x=np.linspace(.6,3.2,1301)
def run(dz=0,dMG=0,dm=0,dA=0,show=False):
    td=0;o=[]
    for sid in RE:
        w=N[N.source_id==sid];q=w[w.solution_type!='SB1'].iloc[0];sb=w[w.solution_type=='SB1'];k=sb.iloc[0] if len(sb) else q;v=S.loc[sid];b=v.tentative_parallax_bias*(1-dz)
        K=(k.semi_amplitude_primary,k.semi_amplitude_primary_error) if k.semi_amplitude_primary==k.semi_amplitude_primary else KE[sid];P=q.period/365.25;i=np.radians(q.inclination)
        a1=K[0]*k.period*86400*np.sqrt(1-k.eccentricity**2)/(2*np.pi)/1.495979e8/np.sin(i);e1=a1*np.sqrt((K[1]/K[0])**2+(np.radians(q.inclination_error)/np.tan(i))**2+(k.eccentricity*k.eccentricity_error/(1-k.eccentricity**2))**2)
        a0=q.semi_major_axis/(q.parallax-b);e0=a0*np.sqrt((q.semi_major_axis_error/q.semi_major_axis)**2+(q.parallax_error/(q.parallax-b))**2+.01**2)
        Mg=v.phot_g_mean_mag-v.ag-dA+5*np.log10((q.parallax-b)/100);m0=M.m1[sid]+dm;sm=max(.08,(M.m1_upper[sid]-M.m1_lower[sid])/2);r=[]
        for l in(0*x,10**(-.4*(MG(x/2)+dMG-2.5*np.log10(2)-Mg))):
            best=(1e9,0,0,0)
            for m1 in np.linspace(m0-4*sm,m0+4*sm,81):
                a=((m1+x)*P*P)**(1/3);c=((a*x/(m1+x)-a1)/e1)**2+((a*(x/(m1+x)-l/(1+l))-a0)/e0)**2+((m1-m0)/sm)**2;c[x>2.4]=1e9;j=c.argmin()
                if c[j]<best[0]:best=(c[j],x[j],l[j],m1)
            r.append(best)
        o.append((sid,r))
    return o
for nm,kw in(('base',{}),('no offset',dict(dz=1)),('half offset',dict(dz=.5)),('dwarfs 0.3 mag fainter',dict(dMG=.3)),('visible stars 0.1 Suns heavier',dict(dm=.1)),('0.1 lighter',dict(dm=-.1)),('0.2 lighter',dict(dm=-.2)),('no dust',dict(dA=-.15))):
    o=run(**kw);print('%-32s sum dark %.1f |'%(nm,sum(r[0][0] for _,r in o)),' '.join('%s d%.1f p%.1f'%(str(s)[:4],r[0][0],r[1][0]) for s,r in o))
print('base, best fits');[print(s,'dark: %.1f, %.2f Suns | pair: %.1f, %.2f Suns, light %.3f, visible star %.2f'%(r[0][0],r[0][1],*r[1])) for s,r in run()]
