import os
import sys,json,numpy as np
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); import rep, esearch as E
T=[];R=[]
for s in (42,43,62,81):
    t,r,_,_=rep.prep(f'data/lc/2736_s{s}.npz','2736'); T.append(t); R.append(r/E.robust_sd(r))
t=np.concatenate(T); r=np.concatenate(R)
z=np.load('data/obs_2736_fold.npz'); tg=z['te']; rg=z['res']; night=np.floor(tg-0.3)
g=np.linspace(0,1,800,endpoint=False)
out=[]
for Ph in np.arange(18.7838,18.7860,0.00002):
    P=Ph/24; ph=(t/P)%1
    prof=np.array([r[np.abs(((ph-x+.5)%1)-.5)<0.03].mean() for x in g]); f=g[int(np.argmax(prof))]
    S=E.pair_stat(t,r,P,1,1,widths=(0.05,0.08))[0]
    T0e=(np.round(3520.0/P-f)+f)*P+2457000-0.012127
    pg=((tg-T0e)/P)%1
    ind=(np.abs(((pg+.5)%1)-.5)<0.04)|(np.abs(((pg-0.50125+.5)%1)-.5)<0.04)
    # night-level: mean residual per in-dip night vs all nights
    nm=np.array([rg[ind&(night==n)].mean() for n in np.unique(night[ind])])
    allm=np.array([rg[night==n].mean() for n in np.unique(night)])
    zg=(nm.mean()-np.median(allm))/(np.std(allm)/np.sqrt(len(nm)))
    out.append((Ph,S,zg,len(nm)))
out=np.array(out); np.save('jointgrid.npy',out)
i=np.argmax(out[:,1]); j=np.argmax(out[:,2])
print('TESS best',out[i]); print('ground best',out[j])
for k in np.argsort(-(out[:,1]/out[:,1].max()+out[:,2]/out[:,2].max()))[:8]: print(np.round(out[k],5))
