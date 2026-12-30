# true aliases only: the transits of one observing run stay where they are, and the number of orbits in the gaps between runs changes
import sys; from all import *; import lc as LC
def prep(c,src):
    P,t0,dur=float(c['period_days']),float(c['transit_bjd_tdb']),float(c['duration_hours'])/24
    if src=='qlp': P,t0,dur,t,y,e,s=clean(c)
    else: t,y,e,s=src(c,dur)
    w=1/e**2; _,Q,Er=scan(t,y,w,P,dur); r=Q/Er; sc=max(1.4826*np.nanmedian(abs(r-np.nanmedian(r))),1)
    b=np.convolve(y,np.ones(5)/5,'same'); bad=abs(b)>max(5*np.median(e)/5**.5*sc,2.5*float(c['depth_ppm'])); bad=np.convolve(bad*1.,np.ones(9),'same')>0
    return P,t0,dur,t[~bad],y[~bad],e[~bad],s[~bad],sc
def alias(c,src='qlp'):
    P,t0,dur,t,y,e,s,sc=prep(c,src); w=1/e**2; run=np.r_[0,np.cumsum(np.diff(t)>60)]; nr=run.max()+1; L=[]
    def z(p,q): d,er,m=depth(t,y,w,p,q,dur); return -d/er/sc
    z0=max(z(P,t0+a*dur) for a in(-.25,0,.25))
    if nr==1: return c['object_name'],P,nr,z0,0,P,99,''
    span=np.ptp(t)
    for i in range(nr):
        k=run==i; mid=(t[k].min()+t[k].max())/2; T=t0+round((mid-t0)/P)*P; half=max(np.ptp(t[k])/2,P); dp=.5*dur/max(half/P,1); dp=min(dp,.03*P); step=dur/6/(span/P)
        for p in np.arange(P-dp,P+dp,step):
            if abs(p-P)*span/P<.7*dur: continue
            for a in(-.3,0,.3): L.append((z(p,T+a*dur),p))
    if not L: return c['object_name'],P,nr,z0,0,P,99,''
    b=max(L); per=lambda p,q:' '.join('%.1f'%(-depth(t[run==i],y[run==i],w[run==i],p,q,dur)[0]/depth(t[run==i],y[run==i],w[run==i],p,q,dur)[1]/sc) for i in range(nr))
    return c['object_name'],P,nr,z0,b[0],b[1],z0**2-b[0]**2,per(P,t0)
if __name__=='__main__':
    with ProcessPoolExecutor(9) as ex: R=list(ex.map(alias,A,chunksize=2))
    w=csv.writer(open('alias2.csv','w'),lineterminator='\n'); w.writerow('planet,period,runs,sigma,sigma_alias,alias_period,dchi2,sigma_per_run'.split(',')); w.writerows([[x if isinstance(x,(str,int)) else round(float(x),5) for x in r] for r in R])
    print('one run only',sum(r[2]==1 for r in R),'| gain over the best alias: above 25: %d, 9 to 25: %d, below 9: %d'%tuple([sum(r[2]>1 and r[6]>25 for r in R),sum(r[2]>1 and 9<r[6]<=25 for r in R),sum(r[2]>1 and r[6]<=9 for r in R)]))
    for r in sorted(R,key=lambda r:r[6]):
        if r[6]<9: print('%-18s P %.5f z %.1f | alias %.5f z %.1f gain %.1f | runs %s'%(r[0],r[1],r[3],r[5],r[4],r[6],r[7]))
