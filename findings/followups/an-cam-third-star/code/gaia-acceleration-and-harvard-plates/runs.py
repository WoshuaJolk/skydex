"""Fits with and without Gaia, held-out data, false Gaia signals, refits with noise, forecast."""
from an import *;import an,json,multiprocessing as mp
from lm import lm
DS=(.1208,.003);h=.05   # e sin w from the eclipse shapes (Southworth 2021)
GAM=(-5.08,.7)          # speed of the pair, Gaia DR4 (2014 to 2020) minus Imbert (about 1978.8)
def vz(q,t):o=traj(par(q),np.r_[t-20.,t+20.],h);n=len(t);return (o[n:,6]-o[:n,6])/40*AUD
def full(q,y,g,wt,wg,wv,use):
    r,gg,o=mod(q,h);z=[(r-y)*use/ST*wt,(gg-g)/GE*wg,[(q[2]-DS[0])/DS[1]]]
    if wv:v=vz(q,np.r_[np.linspace(TG[0],TG[-1],9),np.linspace(2443000.,2444700.,5)-T0]);z.append([(v[:9].mean()-v[9:].mean()-GAM[0])/GAM[1]])
    return np.concatenate(z)
def bad(q):e=np.hypot(q[6],q[7]);return not(.3<np.hypot(q[1],q[2])<.6 and e<.85 and .02<q[4]<5 and 1200<q[5]<60000 and q[5]*(1-e)**1.5>350)
def job(a):
    nm,x,y,g,wg,wv,use=a;f=lambda q:full(q,y,g,1.,wg,wv,use) if not bad(q) else np.full(29+bool(wv),1e3)
    try:c,x,J=lm(f,x,SC,range(12),40)
    except Exception as e:return nm,1e9,x,None
    return nm,c,x,out(x)
FT=np.array([2461407.,2461423.,2461428.,2461444.])+0-T0
def out(x):
    r,g,o=mod(x,h);a=np.hypot(*g[:2]);j=np.hypot(*g[2:]);an_=np.degrees(np.arctan2(g[0]*g[3]-g[1]*g[2],g[0]*g[2]+g[1]*g[3]))
    t=np.array([2461407.,2461423.2,2461428.,2461444.2])-T0
    for _ in range(8):t=line(traj(par(x),t,h),t)
    v=vz(x,np.r_[np.linspace(TG[0],TG[-1],9),np.linspace(2443000.,2444700.,5)-T0]);p=par(x);i,io,O=np.radians([p[5],p[11],p[12]-p[6]])
    return dict(a=a,j=j,ang=an_,held=(r[~USE]*60).tolist(),rms=float(np.sqrt((r[USE]**2).mean())*60),dv=v[:9].mean()-v[9:].mean(),fc=(t+T0).tolist(),mut=np.degrees(np.arccos(np.cos(i)*np.cos(io)+np.sin(i)*np.sin(io)*np.cos(O))))
if __name__=='__main__':
    t0=time.time();S1=np.loadtxt('scan_gaia.txt');S0=np.loadtxt('scan_times.txt');b=S1[0,1:];U=USE*1.;A=np.ones(len(TT));z=np.zeros(len(TT));g=GA;rng=np.random.default_rng(5)
    J=[('times only',S0[k,1:],z,g,0,0,U) for k in range(8)]+[('times only',b,z,g,0,0,U)]+[('times+Gaia',S1[k,1:],z,g,1,0,U) for k in(0,2,7)]+[('all',b,z,g,1,1,A),('all, no old speeds',b,z,g,1,0,A)]
    rot=lambda v,d:np.array([v[0]*np.cos(d)-v[1]*np.sin(d),v[0]*np.sin(d)+v[1]*np.cos(d)])
    for nm,ga in(('false: acceleration x0.5',np.r_[g[:2]*.5,g[2:]]),('false: acceleration x1.5',np.r_[g[:2]*1.5,g[2:]]),('false: jerk turned 90',np.r_[g[:2],rot(g[2:],np.pi/2)]),('false: jerk turned -90',np.r_[g[:2],rot(g[2:],-np.pi/2)]),('false: jerk reversed',np.r_[g[:2],-g[2:]]),('false: jerk mirrored',np.r_[g[:2],rot(g[2:],-2*(np.arctan2(g[0]*g[3]-g[1]*g[2],g[0]*g[2]+g[1]*g[3])))])):J+=[(nm,s,z,ga,1,0,U) for s in(b,S0[0,1:],S0[6,1:])]
    N0=E.error_min.values
    for k in range(30):J+=[('noise times only',S0[k%6,1:],rng.normal(size=len(TT))*N0,g,0,0,U)]
    for k in range(30):J+=[('noise all',b,rng.normal(size=len(TT))*N0,g+rng.normal(size=4)*GE,1,1,A)]
    with mp.Pool(10) as po:R=[r for r in po.imap_unordered(job,J) if r[3]]
    json.dump([[n,c,x.tolist(),o] for n,c,x,o in R],open('runs.json','w'));print(len(R),'of',len(J),round(time.time()-t0))
    print('Gaia: |a| %.3f |j| %.3f angle %.0f'%(np.hypot(*g[:2]),np.hypot(*g[2:]),np.degrees(np.arctan2(g[0]*g[3]-g[1]*g[2],g[0]*g[2]+g[1]*g[3]))))
    for r in sorted(R,key=lambda r:(r[0],r[1])):
        if 'noise' in r[0]:continue
        n,c,x,o=r;print(f"{n:26s} {c:8.1f} a {o['a']:.3f} j {o['j']:.3f} ang {o['ang']:.0f} held {np.round(o['held'],0)} s rms {o['rms']:.1f}s dv {o['dv']:.2f} mut {o['mut']:.0f} m3 {x[4]:.2f} Po {x[5]/365.25:.1f} eo {np.hypot(x[6],x[7]):.2f} fc {np.round(np.array(o['fc'])-2461400,4)}")
    for n in('noise times only','noise all'):
        q=[r for r in R if r[0]==n and r[1]<60];D=np.array([[r[3]['a'],r[3]['j'],r[3]['ang'],*r[3]['held'],r[3]['dv'],r[3]['mut'],r[2][4],r[2][5]/365.25,np.hypot(r[2][6],r[2][7]),*((np.array(r[3]['fc'])-2461400)*1440)] for r in q]);print(n,len(q));print('  p16/50/84\n',np.percentile(D,[2.5,16,50,84,97.5],axis=0).round(3))
