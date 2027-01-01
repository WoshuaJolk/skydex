"""Independent analysis of psfphot light curves (fresh code, not esearch/blind).
30-min medians -> 1-day running median removed -> spin removed by a 3-harmonic fit at the best
spin found in 2-6 h -> paired-box periodogram (two equal boxes half a period apart) 6-100 h."""
import numpy as np,sys
import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
fn,name=sys.argv[1],sys.argv[2]
z=np.load(fn); t=z['t']; A=z['A']; g=np.isfinite(A)&np.isfinite(t); t,A=t[g],A[g]
m=-2.5*np.log10(A/np.median(A))
b=np.floor((t-t.min())/(0.5/24)).astype(int); u=np.unique(b)
tb=np.array([t[b==k].mean() for k in u]); mb=np.array([np.median(m[b==k]) for k in u]); nb=np.array([(b==k).sum() for k in u])
k=nb>=3; tb,mb=tb[k],mb[k]
tr=np.array([np.median(mb[np.abs(tb-x)<0.5]) for x in tb]); mb=mb-tr
mb=np.clip(mb,-0.4,0.6)
def harm(t,P,n=3):
    ph=2*np.pi*t/P; return np.column_stack([np.ones_like(t)]+[f(j*ph) for j in range(1,n+1) for f in (np.cos,np.sin)])
def resid(P):
    M=harm(tb,P); w=np.ones_like(mb)
    for _ in range(3):
        c,*_=np.linalg.lstsq(M*w[:,None],mb*w,rcond=None); r=mb-M@c; s=1.4826*np.median(np.abs(r)); w=(np.abs(r)<3*s).astype(float)
    return r
Ps=np.linspace(2.0,6.0,4000)/24
sc=[1.4826*np.median(np.abs(resid(P)-np.median(resid(P)))) for P in Ps[::4]]
Pspin=Ps[::4][int(np.argmin(sc))]
r=resid(Pspin); s=1.4826*np.median(np.abs(r))
print(name,'bins',len(tb),'spin_h %.4f'%(Pspin*24),'scatter %.3f'%s)
T=tb.max()-tb.min(); best=[]
P=6/24
while P<min(100/24,T/3):
    ph=(tb/P)%1
    for w in (0.06,0.09):
        for f in np.arange(0,0.5,0.01):
            a=np.abs(((ph-f+0.5)%1)-0.5)<w/2; c=np.abs(((ph-f-0.5+0.5)%1)-0.5)<w/2
            if a.sum()<5 or c.sum()<5: continue
            snr=(r[a].mean()/(s/np.sqrt(a.sum())))+(r[c].mean()/(s/np.sqrt(c.sum())))
            best.append((snr,P*24,f,w))
    P*=1+0.005*P/T*24/24
best.sort(reverse=True); top=[]
for x in best:
    if all(abs(x[1]/y[1]-1)>0.02 for y in top): top.append(x)
    if len(top)==5: break
print(' top periods (paired-box SNR, P h):',[(round(a,1),round(p,2)) for a,p,_,_ in top])
snr,Pb,f,w=top[0]; ph=((tb/(Pb/24))-f+0.25)%1
plt.figure(figsize=(7,3.5)); plt.plot(ph,r,'.',ms=2,alpha=.5); 
bb=np.linspace(0,1,61); plt.plot((bb[:-1]+bb[1:])/2,[np.median(r[(ph>=a)&(ph<c)]) for a,c in zip(bb[:-1],bb[1:])],'r-')
plt.gca().invert_yaxis(); plt.ylim(0.4,-0.3); plt.title(f'{name}: independent PSF photometry, folded at {Pb:.2f} h'); plt.xlabel('phase'); plt.ylabel('mag')
plt.tight_layout(); plt.savefig(f'{name}_indep.png',dpi=100)
