# light curves: 30-min bins, own flattening with transits masked; inner planet clock; every alias of the outer period
import glob,re,numpy as np
from astropy.io import fits
T0,PS=1485.40115,739.12290; D=9.27/24
def raw():
    o={}
    for f in sorted(glob.glob('lc/hlsp*')):
        d=fits.open(f)[1].data; s=int(re.search(r's0*(\d+)-',f)[1]); t,y,q,b=d['TIME'],d['SAP_FLUX'],d['QUALITY'],d['SAP_BKG']; k=np.isfinite(t+y)&(q==0); t,y=t[k].astype(float),y[k].astype(float); y/=np.median(y)
        n=np.floor(t*48).astype(int); u=np.unique(n); c=np.array([(n==i).sum() for i in u]); o[s]=(np.array([t[n==i].mean() for i in u])[c>=c.max()*.5],np.array([np.median(y[n==i]) for i in u])[c>=c.max()*.5])
    return o
def flat(t,y,mask,win=1.4): # running median over +-win days, transits masked
    m=np.array([np.median(y[(abs(t-x)<win)&~mask&(np.abs(np.searchsorted(np.where(np.diff(t)>.4)[0]+1,np.arange(len(t)),'right')-np.searchsorted(np.where(np.diff(t)>.4)[0]+1,i,'right'))==0)]) if ((abs(t-x)<win)&~mask).sum()>8 else np.nan for i,x in enumerate(t)]); return y/m
def outer(t): return abs((t-T0+PS/2)%PS-PS/2)<D/2+.04
if __name__=='__main__':
    R=raw(); A=[]
    for s,(t,y) in R.items():
        f=flat(t,y,outer(t)); k=np.isfinite(f); t,f=t[k],f[k]; sd=1.4826*np.median(abs(f[~outer(t)]-np.median(f[~outer(t)]))); g=(f<1+4*sd)&((f>1-6*sd)|outer(t)); A.append(np.c_[t[g],f[g],np.full(g.sum(),sd),np.full(g.sum(),s)]); print('S%d bins %d scatter %.0f ppm, time %.2f-%.2f'%(s,g.sum(),sd*1e6,t[0],t[-1]))
    A=np.concatenate(A); np.savetxt('lc.csv',A,delimiter=',',fmt=['%.5f','%.6f','%.6f','%d']); t,f,sd=A[:,:3].T; o=outer(t); ti,fi,wi=t[~o],f[~o]-1,1/sd[~o]**2
    best=(0,)
    for P in np.arange(10.294,10.302,.00005): # inner planet
        for x in np.arange(0,P,.04):
            k=abs((ti-1468-x+P/2)%P-P/2)<.06; w=wi[k].sum(); dd=-(wi[k]*fi[k]).sum()/w; z=dd*w**.5
            if z>best[0]: best=(z,P,1468+x,dd*1e6,k.sum())
    print('inner planet: snr %.1f P %.5f T0 %.3f depth %.0f ppm bins %d'%best)
    inn=abs((t-best[2]+best[1]/2)%best[1]-best[1]/2)<.12
    print('outer transits:'); 
    for n in range(4): k=abs(t-T0-n*PS)<D/2-.05; print(n,'bins',k.sum(),'depth %.0f +- %.0f'%((1-f[k].mean())*1e6 if k.any() else 0,1e6*(1/max((1/sd[k]**2).sum(),1))**.5))
    print('aliases: depth seen at the predicted extra transits (needs about 2700 ppm)')
    for k_ in range(1,41):
        P=PS/k_; r=[]
        for n in range(-2*k_,4*k_):
            if n%k_==0: continue
            x=T0+n*P; m=(abs(t-x)<D/2-.05)&~inn
            if m.sum()>=3: r.append((x,(1-f[m].mean())*1e6,1e6*(1/(1/sd[m]**2).sum())**.5,m.sum()))
        print('k %2d P %.3f'%(k_,P),'ALLOWED' if not any(d+4*e<1800 for _,d,e,_ in r) else 'excluded',['%.2f: %.0f+-%.0f (%d)'%z for z in r][:4])
