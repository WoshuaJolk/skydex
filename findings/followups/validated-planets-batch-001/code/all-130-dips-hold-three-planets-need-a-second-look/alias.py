# for each planet: glitched transits removed, then chi-square of the box at the entry's period against every other period within 3 percent, at twice and at half the period, and the duration against the longest possible one
from all import *
G={r['source_id']:r for r in csv.DictReader(open('gs.csv'))}
def job2(c):
    P,t0,dur,t,y,e,s=clean(c); w=1/e**2; u,D,W=events(t,y,w,P,t0,dur); _,Q,Er=scan(t,y,w,P,dur); r=Q/Er; sc=max(1.4826*np.nanmedian(abs(r-np.nanmedian(r))),1)
    # glare: a segment-edge stretch that lies more than 5 sigma off; remove such points wherever they are, not only in transit
    b=np.convolve(y,np.ones(5)/5,'same'); bad=abs(b)>max(5*np.median(e)/5**.5*sc,2.5*float(c['depth_ppm'])); bad=np.convolve(bad*1.,np.ones(9),'same')>0; t,y,e,s=t[~bad],y[~bad],e[~bad],s[~bad]; w=1/e**2
    u,D,W=events(t,y,w,P,t0,dur); d=(D*W).sum()/W.sum(); z=d*W.sum()**.5/sc; f=lambda g:(D*W)[g].sum()/W[g].sum()*W[g].sum()**.5/sc if g.any() else np.nan; g=lambda g:(D*W)[g].sum()/W[g].sum() if g.any() else np.nan; se=lambda g:W[g].sum()**-.5*sc if g.any() else np.nan
    o=u%2==1; oe=(g(o)-g(~o))/np.hypot(se(o),se(~o))
    # half phase
    u2,D2,W2=events(t,y,w,P,t0+P/2,dur); sec=(D2*W2).sum()/W2.sum()*W2.sum()**.5/sc if len(u2) else np.nan
    # best phase near the entry's transit at the entry's period, then other periods
    span=np.ptp(t); fr=np.arange(1/(P*1.03),1/(P*.97),dur/8/span); ps=1/fr; best=np.array([np.nanmax((lambda q:q[1]/q[2])(scan(t,y,w,p,dur))) for p in ps])/sc
    m=abs(1/ps-1/P)<1.2*dur/span; zb=best[m].max() if m.any() else np.nan; o2=np.where(~m)[0]; j=o2[best[o2].argmax()]
    R=float(c['radius_earth'])/109.1/np.sqrt(float(c['depth_ppm'])*1e-6);
    # longest central transit for a star with mass equal to radius (solar units); generous for evolved stars
    rho=1/R**2 if R<1.2 else 1.1/R**3; Tm=13*(P/365.25)**(1/3)*rho**(-1/3)
    return c['object_name'],P,len(u),z,oe,sec,zb,best[j],ps[j],zb**2-best[j]**2,dur*24,Tm,dur*24/Tm,R,len(set(s.tolist())),sorted(set(s.tolist()))[0:1]+sorted(set(s.tolist()))[-1:]
if __name__=='__main__':
    with ProcessPoolExecutor(9) as ex: R=list(ex.map(job2,A,chunksize=2))
    w=csv.writer(open('alias.csv','w'),lineterminator='\n'); w.writerow('planet,period,transits,sigma,odd_even_sigma,half_phase_sigma,sigma_best_phase,sigma_next_period,next_period,dchi2,dur_h,longest_h,ratio,rstar,sectors'.split(',')); w.writerows([[x if isinstance(x,(str,int)) else round(float(x),5) for x in r[:-1]] for r in R])
    print('sigma min %.1f median %.1f; odd-even beyond 3: %s; half phase beyond 3.5: %s'%(min(r[3] for r in R),np.median([r[3] for r in R]),[(r[0],round(r[4],1)) for r in R if abs(r[4])>3],[(r[0],round(r[5],1)) for r in R if r[5]>3.5]))
    print('duration / longest possible > 1.1:',[(r[0],round(r[12],2),round(r[13],2)) for r in R if r[12]>1.1]); print('unclear period (gain below 9):')
    for r in sorted(R,key=lambda r:r[9]):
        if r[9]<9: print('  %-18s P %.5f z %.1f | other period %.5f z %.1f, dchi2 %.1f, sectors %d'%(r[0],r[1],r[6],r[8],r[7],r[9],r[14]))
