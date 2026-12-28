"""Harvard plates 1890-1989: when did the eclipses happen, era by era? Forecast of the three-star fit against a steady clock."""
from old import *
k=pd.read_csv('plates.csv');k=k.loc[:,~k.columns.duplicated()];k=k[k.magcal_local_rms<.25].copy();k['r']=k.magcal_magdep-k.groupby('series').magcal_magdep.transform('median');k=k[k.groupby('series').r.transform('size')>=20]
hj=(Time(k.date_jd.values,format='jd',scale='utc').tdb+Time(k.date_jd.values,format='jd').light_travel_time(S,location=EL)).jd-T0;r=k.r.clip(-.6,1.1).values
sc=k.groupby('series').r.transform(lambda x:1.4826*np.median(abs(x-x.median()))).values
P0=20.99842   # steady clock of Southworth 2021 (checked below): main 2458992.01472
def shape(dt,kind,b=.6):   # two uniform discs, equal surface light to first order
    vk=VK[kind];z=np.hypot(dt*vk,b);R1,R2=2.159,2.646;z=np.clip(z,1e-6,None);o=np.zeros(len(z));f=z<=R2-R1;o[f]=np.pi*R1**2;p=(z>R2-R1)&(z<R1+R2);x=z[p]
    a=np.arccos(np.clip((x*x+R1*R1-R2*R2)/(2*x*R1),-1,1));c=np.arccos(np.clip((x*x+R2*R2-R1*R1)/(2*x*R2),-1,1));o[p]=R1*R1*(a-np.sin(2*a)/2)+R2*R2*(c-np.sin(2*c)/2)
    I=(1.12,.92)[kind];return -2.5*np.log10(1-o*I/(np.pi*(1.12*R1**2+.92*R2**2)))
o=traj(par(b),np.array([TT[K0==0][1],TT[K0==1][3]]),h);VK=np.hypot(o[:,3],o[:,4])*RS;print('speed solar radii/day',VK.round(2),'full width (h)',(2*4.8/VK*24).round(1))
def tm(q):return [e[0] for e in ecl(q,-48500,-10500)]
def off(t,e):i=np.clip(np.searchsorted(e,t),1,len(e)-1);i=np.where(abs(e[i]-t)<abs(e[i-1]-t),i,i-1);return t-e[i]
def like(x,w,m):   # robust, free size of the dip and base level
    A=np.array([m,np.ones(len(m))]).T;W=np.ones(len(x))
    for _ in range(8):c=np.linalg.lstsq(A*(W/w)[:,None],x*W/w,rcond=None)[0];z=(x-A@c)/w;W=1/np.sqrt(1+(z/2.5)**2)
    return (6.25*np.log1p((z/2.5)**2)).sum(),c[0]
if __name__=='__main__':
    t0=time.time()
    with mp.Pool(10) as po:M=po.map(tm,[b]+Q[:19])
    n0=np.arange(-2400,-480);ref=[2458992.01472-T0+n0*20.998422,2459008.380281-T0+n0*20.998422]
    ep=[(-50000,-37500),(-37500,-32000),(-32000,-28000),(-28000,-24000),(-24000,-11000)];g=np.random.default_rng(4);sh=np.arange(-.45,.4501,.01);rows=[]
    gap=16.365;WR=[[u for u in g.uniform(1.,20.,90) if abs(u+gap-21)>1 and abs(u-gap)>1][:60] for _ in(0,1)]   # moved clocks, not onto the other eclipse
    print('plates',len(r),'years %.1f to %.1f'%(yr(hj.min()),yr(hj.max())))
    for kd in(0,1):
        for lo,hi in ep:
            s=(hj>lo)&(hj<hi);t=hj[s];x=r[s];w=sc[s];d0=off(t,M[0][kd]);near=abs(d0)<.35
            L=np.array([like(x,w,shape(d0-u,kd)) for u in sh]);n=like(x,w,np.zeros(len(x))+1e-9*g.normal(size=len(x)))[0];i=L[:,0].argmin();ok=L[:,0]<L[i,0]+1;er=max((sh[ok].max()-sh[ok].min())/2,.01)
            wr=[like(x,w,shape(off(t-u,M[0][kd]),kd))[0] for u in WR[kd]]
            y=yr(t[near]).mean();fs=[np.interp(t[near].mean(),m[kd],m[kd]-np.interp(m[kd],ref[kd],ref[kd]) if 0 else off(m[kd],ref[kd])) for m in M]
            seen=fs[0]+sh[i];rows.append((['main','second'][kd],round(y,1),int(near.sum()),round(n-L[i,0],1),round(n-min(wr),1),round(sh[i]*1440),round(er*1440),round(fs[0]*1440),round(np.std(fs)*1440),round(seen*1440),round(L[i,1],2)))
    D=pd.DataFrame(rows,columns='eclipse year plates gain best_of_60_wrong_clocks seen_minus_threestar_min error_min threestar_minus_steady_min forecast_spread_min seen_minus_steady_min size'.split());print(D.to_string(index=False));D.to_csv('plate_times.csv',index=False)
    D['good']=(D.gain>20)&(D.gain>2*D.best_of_60_wrong_clocks)&(D.error_min<60);D.to_csv('plate_times.csv',index=False);print('good:',D.good.tolist());Q_=D[D.good];e=np.hypot(Q_.error_min,Q_.forecast_spread_min)
    print('chi2 of %d good values: three-star %.1f, steady clock %.1f'%(len(Q_),((Q_.seen_minus_threestar_min/e)**2).sum(),((Q_.seen_minus_steady_min/Q_.error_min)**2).sum()))
    a=D[D.eclipse=='main'].reset_index(drop=True);c=D[D.eclipse=='second'].reset_index(drop=True)
    for j in range(5):
        if a.good[j] and c.good[j]:print('%.0f gap second-main, change against today: seen %d +- %d min, three-star %d'%(a.year[j],c.seen_minus_steady_min[j]-a.seen_minus_steady_min[j],np.hypot(a.error_min[j],c.error_min[j]),c.threestar_minus_steady_min[j]-a.threestar_minus_steady_min[j]))
    # best common period change that removes the rest
    x=(Q_.year-2020)/100;w=1/np.array(Q_.error_min)**2;z=np.array(Q_.seen_minus_steady_min);s0=(w*x*z).sum()/(w*x*x).sum();print('steady clock with its own best period: chi2 %.1f'%((w*(z-s0*x)**2).sum()))
    x=(Q_.year-2020)/100;w=1/e**2;z=Q_.seen_minus_threestar_min;s1=(w*x*z).sum()/(w*x*x).sum();print('with a period correction of %.2f s: chi2 %.1f'%(s1*60/(36525/20.998),(w*(z-s1*x)**2).sum()));p=par(b);print('mean period etc',b.round(4))
    import json as J;yy=np.arange(1890,2030,1.);out={}
    for kd,nm in((0,'main'),(1,'second')):
        E_=ecl(b,-48500,1500)[kd][0];d=off(E_,2458992.01472-T0+np.arange(-2400,120)*20.998422 if kd==0 else 2459008.380281-T0+np.arange(-2400,120)*20.998422)*1440;y=yr(E_);out[nm]=[[float(u),round(float(np.interp(u,y,d)),1)] for u in yy[::2]]
        g_=D[(D.eclipse==nm)&D.good];out[nm+'_plates']=[[a,float(b_),float(c_)] for a,b_,c_ in zip(g_.year,g_.seen_minus_steady_min,g_.error_min)]
    J.dump(out,open('plot.json','w'))
