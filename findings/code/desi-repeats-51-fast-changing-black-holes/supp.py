import csv,pickle,sys,numpy as np,matplotlib;matplotlib.use('Agg');import matplotlib.pyplot as plt
from cand import *;import lca;from plot import sm
D='data/';O=sys.argv[1];A=sys.argv[2]
R=list(csv.DictReader(open(D+'candidates.csv')));fr={r[0]:r for r in pickle.load(open('data/free.pkl','rb'))}
for c in R:
    s=1 if c['direction']=='brighter' else -1;x=[s*float(c[k])/float(c[e]) for k,e in(('ztf_g_brightening','ztf_g_err'),('w1_brightening','w1_err')) if c[k] and float(c[e])>0]
    c['independent_light_agrees_3sigma']=str(any(v>3+1e-9 for v in x));c['independent_light_opposes_3sigma']=str(any(v<-3 for v in x));c['second_method_sigma']='%.1f'%fr[c['name']][5]
with open(D+'candidates.csv','w') as f: w=csv.DictWriter(f,list(R[0]));w.writeheader();w.writerows(R)
g=[c for c in R if not c['doubt']];print(len(g),'agree',sum(c['independent_light_agrees_3sigma']=='True' for c in g),'oppose',[c['name'] for c in g if c['independent_light_opposes_3sigma']=='True'],'none',sum(c['independent_light_agrees_3sigma']=='False' for c in g))
K={c['name']:(i,c) for i,c in enumerate(lca.CS)}
fs={L:open(f'{O}/spectra_{"h_alpha" if L=="Ha" else "h_beta"}.csv','w') for L in LINES};[f.write('name,rest_wavelength_A,flux_first,err_first,flux_second,err_second\n') for f in fs.values()]
lc=open(f'{O}/light_curves.csv','w');lc.write('name,band,mjd,magnitude,error,points\n')
fig,ax=plt.subplots(9,6,figsize=(20,23),gridspec_kw=dict(hspace=.42,wspace=.2,left=.03,right=.99,top=.985,bottom=.02));ax=ax.ravel()
for p,d in enumerate(g):
    i,c=K[d['name']];lab=int(c['lab']);z=float(c['z']);w=W/(1+z)
    n=next(k for k in np.where(T['lab']==lab)[0] if abs(S['MEAN_MJD'][T.i[k]]-float(c['mjd1']))<.01 and abs(S['MEAN_MJD'][T.j[k]]-float(c['mjd2']))<.01);t=T[n];f1,v1=spec(t.i);f2,v2=spec(t.j);f2=f2*t.k;v2=v2/t.k**2
    for L,(a,b) in(('Hb',(4700,5050)),('Ha',(6400,6760))):
        for q in np.arange(a,b,5.):
            m=(w>=q)&(w<q+5);o=[]
            for f,v in((f1,v1),(f2,v2)):
                s=v[m].sum();o+=[(f[m]*v[m]).sum()/s,s**-.5] if s>0 else [None,None]
            if None not in o: fs[L].write(f"DESI {d['name']},{q+2.5:.1f},"+','.join('%.3f'%x for x in o)+'\n')
    a=ax[p];lo,hi=((4700,5050) if c['line']=='Hb' else (6400,6760));m=(w>lo)&(w<hi);ys=[sm(w,f,v,9)[m] for f,v in((f1,v1),(f2,v2))]
    for y,col in zip(ys,('#2a6fbb','#d1495b')): a.plot(w[m],y,color=col,lw=.8)
    y=np.concatenate(ys);y=y[np.isfinite(y)];q=np.percentile(y,[1,88]);a.set_ylim(q[0]-.15*np.ptp(q),q[1]+.9*np.ptp(q));a.set_xlim(lo,hi);a.set_title(d['name'][:10]+d['name'][10:]+(' Hβ ' if c['line']=='Hb' else ' Hα ')+d['days']+' d',fontsize=8.5);a.tick_params(labelsize=7)
    for b in('w1','w2'):
        for x in lca.wlc(i,b): lc.write(f"DESI {d['name']},WISE {b.upper()},{x[0]:.2f},{x[1]:.3f},{x[2]:.3f},{x[3]}\n")
    for k,b in((1,'ZTF g'),(2,'ZTF r')):
        l=lca.zlc(i,k)
        if l is None: continue
        u=np.floor(l[0]/30)
        for h in np.unique(u):
            s=u==h;lc.write(f"DESI {d['name']},{b},{l[0][s].mean():.2f},{np.median(l[1][s]):.3f},{max(np.median(l[2][s])/np.sqrt(s.sum()),.005):.3f},{s.sum()}\n")
for a in ax[len(g):]: a.axis('off')
fig.savefig('data/all51.png',dpi=75)
from PIL import Image
im=Image.open('data/all51.png').convert('RGB')
for q in(80,65,50,35,25,15):
    im.save(A+'/all_51_spectra.webp',quality=q,method=6)
    import os
    if os.path.getsize(A+'/all_51_spectra.webp')<148000: print('webp q',q);break
