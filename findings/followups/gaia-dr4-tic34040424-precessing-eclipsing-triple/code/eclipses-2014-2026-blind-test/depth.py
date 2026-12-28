"""Did the depth change? Model times, but one path across the star for all years; then 2014 against 2018; then the stray night."""
from ctl import *
tc,b,p=ecl(x0,-3300,3700,.08);L=traj(x0,tc,.08);v=line(L,tc)[2];tc,b,v=tc[p],b[p],v[p];R=x0[15];n=np.abs(t[:,None]-tc[None]).argmin(1);dt=t-tc[n]
def fix(c,sel=slice(None)):
    """path at distance c (star radii) from the centre, times and speeds of the model"""
    o=np.zeros((len(t),7));o[:,0]=v[n]*dt/RS;o[:,1]=c*R/RS;o[:,2]=-1;return np.where(V,-2.5*np.log10(flux(o,R,K*R,u=(.47,.23))),-2.5*np.log10(flux(o,R,K*R,u=(.60,.17))))
m=m_(x0);cs=np.arange(0,1.1,.02);M=[fix(c) for c in cs];g_=[gain(q) for q in M];k=int(np.argmax(g_));print('changing path %.0f; best fixed path b/R1=%.2f: %.0f; loss %.0f'%(gain(m),cs[k],g_[k],gain(m)-g_[k]))
def per(lo,hi):
    a=(G.yr>lo)&(G.yr<hi)&(abs(dt)<.35);a=a.values;c2=np.array([((r[a]-q[a])**2/s[a]**2).sum() for q in M]);i=c2.argmin();ok=cs[c2<c2.min()+1.33];return a.sum(),(abs(m[a])>.01).sum(),cs[i],ok.min(),ok.max(),np.median(abs(b[(yr(tc)>lo)&(yr(tc)<hi)]))/R,c2.min()
for lo,hi in((2014,2015.5),(2015.5,2017),(2017,2018.3),(2018.3,2019.2),(2019.2,2020.2),(2020.2,2021.7),(2021.7,2022.7),(2022.7,2023.7),(2023.7,2024.3),(2024.3,2025.3),(2025.3,2026.3),(2026.3,2027)):print(lo,hi,'images %d in eclipse %d  b/R1 measured %.2f [%.2f %.2f]  model %.2f chi2 %.1f'%per(lo,hi))
a=(G.yr<2015)&(m>.01);print('2014 night with the 2018 path (.86): chi2 %.1f, with the model %.1f, n %d'%(((r[a]-fix(.8592)[a])**2/s[a]**2).sum(),((r[a]-m[a])**2/s[a]**2).sum(),a.sum()));print(G[a][['bjd','r','s','camera']].assign(m=m[a],full18=fix(.8592)[a]).round(4).to_string())
D2_=pd.read_pickle('D.pkl');z=D2_[(abs(D2_.bjd-2460574)<1.6)];print(z[['bjd','r','s','quality','camera','mod']].round(4).to_string());print('days from next eclipse',(tc-(2460574-T0))[np.abs(tc-(2460574-T0)).argmin()])
