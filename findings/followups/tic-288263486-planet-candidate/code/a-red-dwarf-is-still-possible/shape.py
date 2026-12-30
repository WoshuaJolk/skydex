# star-shaped mask at the catalogue position, light in units of the light expected from the TESS magnitude; shape, odd and even, half phase, glow over the orbit; ZTF depth by colour
from lc2 import *
from astropy.wcs import WCS
import csv
POS={'a':(123.445619,-13.812977),'b':(98.551121,-13.147528)}; BAD={('b',110)}
def light(a):
    n,P,T0,D=S[a]; O=[]
    for f in sorted(glob.glob(f'tc/{a}/*.fits')):
        s=int(f.split('-s')[1][:4]); 
        if (a,s) in BAD: continue
        h=fits.open(f); d=h[1].data; c=d['FLUX'].astype(float); t=d['TIME'].astype(float)+2457000; ok=np.isfinite(t)&(d['QUALITY']==0)&np.isfinite(c).all((1,2))&(np.nansum(c,(1,2))>0); t,c=t[ok],c[ok]
        if len(t)<200: continue
        b=np.floor(t*144).astype(int) if np.median(np.diff(t))<.006 else np.arange(len(t)); u,i=np.unique(b,return_inverse=True); m=np.bincount(i); t=np.bincount(i,t)/m; C=np.zeros((len(u),)+c.shape[1:]); np.add.at(C,i,c); C/=m[:,None,None]
        px,py=WCS(h[2].header).all_world2pix([POS[a]],0)[0]; px,py=px-.0,py-.0; y,x=np.mgrid[:13,:13]; G=np.exp(-((x-px)**2+(y-py)**2)/2/.85**2); G/=G.sum(); q=np.hypot(x-px,y-py); N=q<3.2; im=np.median(C,0); ph=(t-T0+P/2)%P-P/2; out=abs(ph)>D/24*.7
        # each frame: star shape + smooth sky plane + the median image scaled (jitter terms from the image gradient)
        gy,gx=np.gradient(im); B=np.stack([G[N],np.ones(N.sum()),(x-px)[N],(y-py)[N],gx[N],gy[N]],1); r=(C-im)[:,N]; z=np.linalg.lstsq(B,r.T,rcond=None)[0][0]/(10**(-.4*(13.9-20.44))); seg=np.r_[0,np.cumsum(np.diff(t)>.5)]
        for g in range(seg.max()+1):
            m=seg==g
            if m.sum()<80: continue
            w=out&m; dt=np.median(np.diff(t[m])); k=w.copy(); med=np.interp(t[m],t[w],median_filter(z[w],int(.8/dt)|1,mode='nearest')); v=z[m]-med; e=1.4826*np.median(abs(v[out[m]]-np.median(v[out[m]]))); j=(abs(v)<5*e)|((v>-.06)&(v<0)&~out[m]); j[:4]=False; j[-4:]=False; O.append((s,t[m][j],v[j]*1e2,np.full(j.sum(),e*1e2),dt*24))
    return O
DD=np.arange(1,5.01,.1); TC=np.arange(-.5,.51,.1); RA=(.05,.12,.2,.3,.4,.5)
def ev(O,P,T0):
    E=[]
    for s,t,y,e,dt in O:
        for k in np.unique(np.round((t-T0)/P)):
            x=(t-T0-k*P)*24; m=abs(x)<8
            if m.sum()<.7*16/dt: continue
            E.append((x[m],y[m],e[m],dt,k,s))
    return E
def suff(E):
    Q=np.zeros((len(E),len(DD),len(TC),len(RA),5))
    for i,(x,y,e,dt,k,s) in enumerate(E):
        w=1/e**2; sub=np.linspace(-.5,.5,5)*dt
        for b,tc in enumerate(TC):
            a=abs(x[:,None]+sub-tc)
            for d,F in enumerate(DD):
                for r,ra in enumerate(RA): m=np.clip((F/2-a)/(ra*F),0,1).mean(1); Q[i,d,b,r]=(w.sum(),(w*m).sum(),(w*m*m).sum(),(w*y).sum(),(w*m*y).sum())
    return Q
def best(Q): W,A,B,Y,C=np.moveaxis(Q,-1,0); n=C-A*Y/W; v=B-A*A/W; g=np.where(n<0,n*n/v,0); i=np.unravel_index(g.argmax(),g.shape); return DD[i[0]],RA[i[2]],-(n/v)[i],g[i]
if __name__=='__main__':
    a=sys.argv[1]; n,P,T0,D=S[a]; O=light(a); E=ev(O,P,T0); Q=suff(E); b=best(Q.sum(0)); rng=np.random.default_rng(1); R=np.array([best(Q[rng.integers(0,len(E),len(E))].sum(0))[:3] for _ in range(400)]); p=lambda v:np.round(np.percentile(v,[2.5,16,50,84,97.5]),2).tolist()
    print(n,'dips',len(E),'full length %.1f h, ramps %.2f of it, depth %.2f%%, gain %.0f'%b); print('  resampled: length',p(R[:,0]),'ramp share',p(R[:,1]),'depth',p(R[:,2]))
    F=lambda k:sum(k); k=np.array([e[4] for e in E]); di=np.argmin(abs(DD-b[0])); ri=RA.index(b[1]); 
    def dp(sel): W,A,B,Y,C=Q[sel][:,di,5,ri].sum(0).T if False else Q[sel][:,di,5,ri].sum(0); v=B-A*A/W; return -(C-A*Y/W)/v,v**-.5
    rn=lambda sel:np.std([dp(np.array([i]))[0] for i in np.where(sel)[0]],ddof=1)/sel.sum()**.5; o=k%2==1; print('  odd %.2f+-%.2f even %.2f+-%.2f'%(dp(o)[0],rn(o),dp(~o)[0],rn(~o)),'| per sector',' '.join('s%d %.2f+-%.2f'%(s,dp(np.array([e[5]==s for e in E]))[0],rn(np.array([e[5]==s for e in E]))) for s in sorted({e[5] for e in E})))
    E2=ev(O,P,T0+P/2); Q=suff(E2); al=np.ones(len(E2),bool); print('  half phase %.3f+-%.3f'%(dp(al)[0],rn(al)))
    t=np.concatenate([o[1] for o in O]); 
    for flt in('zg','zr','zi'):
        L=[(float(r['hjd']),float(r['mag']),float(r['magerr']),r['oid']) for r in csv.DictReader(open(f'ztf_{a}.csv')) if r['filtercode']==flt and r['catflags'] in('0','2')]
        if len(L)<60: continue
        t=np.array([l[0] for l in L]); m=np.array([l[1] for l in L]); oi=np.array([l[3] for l in L]); 
        for u in set(oi): m[oi==u]-=np.median(m[oi==u])
        x=abs((t-T0+P/2)%P-P/2)*24; i=x<D/2*.75; q=x>D/2*1.3; sc=1.4826*np.median(abs(m[q]-np.median(m[q]))); g=abs(m)<5*sc+.03; i&=g; q&=g; de=100*(1-10**(-.4*(m[i].mean()-m[q].mean()))); N=[m[g][(j<D/2*.75)].mean() for j in [abs((t[g]-T0-f*P+P/2)%P-P/2)*24 for f in np.linspace(.1,.9,60)]]; print('  ZTF %s: %d points, %d in dip, depth %.2f+-%.2f%% (scatter of other phases %.2f%%)'%(flt,g.sum(),i.sum(),de,100*.92*sc/i.sum()**.5,100*.92*np.std(N)))
