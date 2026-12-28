"""All five sectors: position of the lost light, with odds taken from fake eclipse times in the same data"""
import sys;sys.argv=['x'];from cen import *
import cen,multiprocessing as mp
def load(k):
    if k[0:3]=='s10':return sector(k)
    h=fits.open(f'{k}_tp.fits');d=h[1].data;F=d['FLUX'].astype(float);ok=((d['QUALITY']&~(128+4096+32768))==0)&(d['TIME']>0)&np.isfinite(F).all((1,2))&(np.nansum(F,(1,2))!=0);F=F[ok];t=d['TIME'][ok].astype(float);med=np.median(F,0);bg=med<np.percentile(med,25);F=F-np.median(F[:,bg],1)[:,None,None]
    w=WCS(h[2].header);x,y=w.all_world2pix(*A,0);o=w.all_pix2world([[x,y],[x+1,y],[x,y+1]],0);J=np.array([(o[1]-o[0])*[cd,1],(o[2]-o[0])*[cd,1]]).T*3600
    return t,F,np.c_[d['POS_CORR1'][ok],d['POS_CORR2'][ok]].astype(float),float(x),float(y),J
def ev(t,F,tc,pc,mn):
    h=(t-tc)*24;w=abs(h)<8;h,F,p=h[w],F[w],pc[w];i=abs(h)<1.05;o=abs(h)>2
    if i.sum()<mn or (h[o]<0).sum()<2*mn or (h[o]>0).sum()<2*mn:return None
    X=np.c_[np.vander(h,3),p-p[o].mean(0)];c,*_=np.linalg.lstsq(X[o],F[o].reshape(o.sum(),-1),rcond=None);return (X[i]@c-F[i].reshape(i.sum(),-1)).mean(0).reshape(11,11)
def run(k):
    t,F,pc,x,y,J=load(k);dt=np.median(np.diff(t))*24;mn=max(3,int(1.4/dt));n0=int(np.ceil((t[0]-T0)/P));m=np.abs((t-T0+P/2)%P-P/2)*24>2;Im=F[m].mean(0);dv=deriv(Im);ns=range(n0-1,n0+7)
    e=[ev(t,F,T0+n*P,pc,mn) for n in ns];e=[q for q in e if q is not None];c=[shift(q,Im,x,y,dv) for q in e];al=np.mean([q[0] for q in c]);S=[J@(-q[1:]/q[0]) for q in c];fk=[]
    for ph in np.arange(.05,.96,.03):
        if abs(ph-.5)<.04:continue
        for n in ns:
            q=ev(t,F,T0+(n+ph)*P,pc,mn)
            if q is not None:v=J@(-shift(q,Im,x,y,dv)[1:]/al);fk.append([v@uv,v@[-uv[1],uv[0]]])
    return k,al,[[float(s@uv),float(s@[-uv[1],uv[0]])] for s in S],fk
if __name__=='__main__':
    with mp.Pool(5) as po:R=po.map(run,('s4','s31','s105','s106','s107'))
    g=np.random.default_rng(1);M=[];W=[];Fk=[]
    for k,al,S,fk in R:
        S,fk=np.array(S),np.array(fk);fk=fk-np.median(fk,0);sd=1.4826*np.median(abs(fk),0);r=fk.std(0);print('%s depth %.4f, %d eclipses along %s across %s | fake times %d: robust noise %.2f, full scatter %.2f'%(k,al,len(S),S[:,0].round(2).tolist(),S[:,1].round(2).tolist(),len(fk),sd[0],r[0]))
        for s in S:M.append(s);W.append(1/r**2);Fk.append(fk)
    M,W=np.array(M),np.array(W);mu=(M*W).sum(0)/W.sum(0);N=100000;sim=np.zeros((N,2))
    for w,fk in zip(W,Fk):sim+=fk[g.integers(len(fk),size=N)]*w
    sim/=W.sum(0);s=sim.std(0);print('all %d eclipses: along %.2f +- %.2f, across %.2f +- %.2f; median along %.2f'%(len(M),mu[0],s[0],mu[1],s[1],np.median(M[:,0])))
    a,b=-fB*L,(1-fB)*L;print('expected A %.2f, B %.2f; chance of a value this high if A is eclipsed: %.5f; chance of a value this far from B: %.3f'%(a,b,(sim[:,0]+a>=mu[0]).mean(),(abs(sim[:,0])>=abs(mu[0]-b)).mean()))
    ch=((M[:,0]-mu[0])**2*W[:,0]).sum();print('scatter of the eclipses: chi2 %.1f for %d'%(ch,len(M)-1))
    bs=[(lambda j:(M[j,0]*W[j,0]).sum()/W[j,0].sum())(g.integers(len(M),size=len(M))) for _ in range(20000)];print('error from the scatter of the eclipses themselves (bootstrap): %.2f, share below A %.4f'%(np.std(bs),np.mean(np.array(bs)<=a)));json.dump([[k,S] for k,_,S,_ in R],open('odds.json','w'))
