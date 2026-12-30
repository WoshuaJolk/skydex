import sys,numpy as np,json,math
def load(f): z=np.load(f); return z['t']/1e6,z['el'].astype(float),z['nep'],float(z['dE'])
def series(el,far): # a only beyond `far` au, first such sample = a0
    a=el[:,:,0].copy(); a[el[:,:,6]<far]=np.nan; a0=np.array([c[~np.isnan(c)][0] for c in a.T]); return a,a0
def exc(t,a,a0,T): return np.nanmax(np.abs(a[t<=T]-a0),axis=0)
def lost(t,el):
    q=el[:,:,0]*(1-el[:,:,1]); bad=(q<33)|(el[:,:,0]>2000)|(el[:,:,0]<50)|(el[:,:,1]>=1); return np.where(bad.any(0),t[bad.argmax(0)],np.inf),q
def lam(el): e=np.clip(el[:,:,1],0,.999999); f=el[:,:,5]; E=2*np.arctan(np.sqrt((1-e)/(1+e))*np.tan(f/2)); vp=el[:,:,3]+el[:,:,4]; return E-e*np.sin(E)+vp,vp
def gap(ph): p=np.sort(np.degrees(ph)%360,axis=0); return np.maximum(np.diff(p,axis=0).max(0),p[0]+360-p[-1])
def res(t,el,nep,m,n,T=10): k=t<=T; L,vp=lam(el[k]); return gap(m*L-n*nep[k,0][:,None]-(m-n)*vp)
aN=30.0700
def reslist(a,w): return [(m,n,aN*(m/n)**(2/3)) for n in range(1,6) for m in range(n+1,400) if math.gcd(m,n)==1 and abs(aN*(m/n)**(2/3)*(1.0)-a)<w]
if __name__=='__main__':
    k=sys.argv[1]
    if k=='pluto':
        t,el,nep,dE=load('data/c_pluto.npz'); print('E Pluto: empty sector, deg:',{f'{m}:{n}':np.round(res(t,el,nep,m,n),0).tolist() for m,n in((3,2),(5,3),(7,4))},'dE',dE)
    if k in('c_c34','c_sy99','c_vp113'):
        t,el,nep,dE=load(f'data/{k}.npz'); a,a0=series(el,0 if k=='c_vp113' else 100); tl,q=lost(t,el); T=t[-1]; ex=exc(t,a,a0,T); print(k,'to',T,'Myr, dE %.1e'%dE,'| a0',np.round(a0[:3],1),'| excursion median %.1f range %.1f-%.1f'%(np.median(ex),ex.min(),ex.max()),'| share >0.0375:',int((ex/a0>.0375).sum()),'of',len(ex),'| lost',int(np.isfinite(tl).sum()),'| q range %.1f-%.1f'%(np.nanmin(q),np.nanmax(q)))
        for T1 in(100,300,1000):
            if t[-1]>=T1-.2:
                w=np.abs(t-T1)<=1; af=np.nanmedian(a[w],axis=0); d=af-a0; p=np.percentile(d,[16,50,84]); print(f'   at {T1} Myr: change of a 16/50/84 per cent',np.round(p,1),'half range',round((p[2]-p[0])/2,1))
