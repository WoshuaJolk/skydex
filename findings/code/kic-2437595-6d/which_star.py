"""which_star.py : which star loses the light? Reads images_part*.npy from measure_images.py. Every Gaia star within 16 arcsec, and every place on a grid, is tried as the only source of the missing light.
Trials: a made-up dip is put on this star, or on the cluster member 2.5 arcsec away, in images from 28 other phases of the orbit. The made-up dip gets the star shape of another quarter (same place on the detector), so that errors in the star shape count too."""
import glob,json,sys,numpy as np; from measure_images import base,G,FL,SEP,TG
R=sorted([r for f in sorted(glob.glob('images_part*.npy')) for r in np.load(f,allow_pickle=True)],key=lambda r:r['Q']); NB=int(np.argsort(SEP)[1]); GR=np.arange(-5,5.01,.2); rng=np.random.default_rng(1); out={}
def tm(r,x,y,c=None): return base(r['X']-x,r['Y']-y)@(r['c'] if c is None else c)*FL[TG]
OFF=np.array([(a,b) for b in GR for a in GR])      # east, north
for r in R:
    r['T']=np.array([tm(r,x,y)*FL[i]/FL[TG] for i,x,y in r['stars']]); r['id']=[i for i,_,_ in r['stars']]; q=OFF@r['jac'].T; n_=len(r['X']); g_=(base((r['X'][None]-q[:,:1]).ravel(),(r['Y'][None]-q[:,1:]).ravel())@r['c']*FL[TG]).reshape(-1,n_); r['gI']=g_@r['I']; r['gb']=(r['gI']*g_).sum(1); r['Tb']=np.einsum('ij,jk,ik->i',r['T'],r['I'],r['T']); o=[s for s in R if s['Q']%4==r['Q']%4 and s is not r]; r['alt']=min(o,key=lambda s:abs(s['Q']-r['Q']))['c']; r['xy']={i:(x,y) for i,x,y in r['stars']}; r['e1']=float((r['T'][r['id'].index(TG)]@r['I']@r['T'][r['id'].index(TG)])**-.5)
IDS=R[0]['id']; it,ib=IDS.index(TG),IDS.index(NB)
def score(D):
    """D: per quarter (number of dips, mean image). -> chi2 gain and loss for every star, for every place"""
    A=B=a=b=0
    for r,(n,d) in zip(R,D):
        if not n: continue
        k=r['I']@d*n; A=A+r['T']@k; B=B+r['Tb']*n; a=a+r['gI']@d*n; b=b+r['gb']*n
    f=lambda u,v: np.where(u>0,u*u/v,0); return f(A,B),A/B,B**-.5,f(a,b)
real=[(len(r['real']),np.mean([a for _,a in r['real']],0) if r['real'] else 0) for r in R]; c,l,e,g=score(real); top=c.max(); place=lambda g:OFF[int(g.argmax())]
F=np.concatenate([(r['fake'][1]@r['I']@r['T'][it])*r['e1'] for r in R]); out['scatter_of_single_images']=round(float(F.std()),2)
out['stars']=[dict(sep=round(float(SEP[IDS[i]]),1),G=round(float(G[IDS[i],2]),2),own_dip_percent=round(100*float(l[i]),3),error=round(100*float(e[i]),3),sigma=round(float(c[i])**.5,1),chi2_worse=round(float(top-c[i]),1)) for i in np.argsort(-c)[:10]]
out['free_place']=dict(east=round(float(place(g)[0]),1),north=round(float(place(g)[1]),1),chi2_better_than_target=round(float(g.max()-c[it]),1)); s1=lambda D:(lambda s:(place(s[3]),s[0][it]-s[0][ib]))(score(D))
b=[]
for _ in range(400): k=rng.integers(0,len(R),len(R)); w=np.bincount(k,minlength=len(R)); p,d=s1([(n*w[i],im) for i,(n,im) in enumerate(real)]); b.append((*p,d))
b=np.array(b); out['quarters_drawn_again']=dict(east=[round(float(b[:,0].mean()),2),round(float(b[:,0].std()),2)],north=[round(float(b[:,1].mean()),2),round(float(b[:,1].std()),2)],target_minus_near_star_chi2=[round(float(x)) for x in np.percentile(b[:,2],[0,2.5,50,97.5])])
# both stars at once
M=np.zeros((2,2)); v=np.zeros(2)
for r,(n,d) in zip(R,real):
    if n: T=r['T'][[it,ib]]; M+=T@r['I']@T.T*n; v+=T@r['I']@d*n
C=np.linalg.inv(M); x=C@v; out['both_stars_at_once_percent']=dict(this_star=[round(100*x[0],3),round(100*C[0,0]**.5,3)],star_at_2_5_arcsec=[round(100*x[1],3),round(100*C[1,1]**.5,3)])
Q=[]
for r,(n,d) in zip(R,real):
    if n: k=r['I']@d*n; u=[(lambda a,b:(a*a/b if a>0 else 0))(r['T'][j]@k,r['T'][j]@r['I']@r['T'][j]*n) for j in (it,ib)]; Q.append(dict(quarter=r['Q'],dips=n,loss_ppm=[round(1e6*float(r['T'][it]@k/(r['T'][it]@r['I']@r['T'][it]*n))),round(1e6*r['e1']/n**.5)],target_better_than_near_star_by_chi2=round(float(u[0]-u[1]),1)))
out['by_quarter']=Q; out['place_by_season']={}
for s in range(4): p,d=s1([(n if r['Q']%4==s else 0,im) for r,(n,im) in zip(R,real)]); out['place_by_season']['season %d'%s]=dict(east=round(float(p[0]),1),north=round(float(p[1]),1),target_minus_near_star_chi2=round(float(d),1))
# trials
tr={}
for name,i,j in (('dip put on this star',TG,it),('dip put on the star at 2.5 arcsec',NB,ib)):
    z=[]
    for ph in range(28):
        D=[]
        for r in R:
            J,N=r['fake']; m=N[J==ph]; n=len(m); D.append((n,m.mean(0)+float(l[j])*tm(r,*r['xy'][i],c=r['alt'])*FL[i]/FL[TG]) if n else (0,0))
        p,d=s1(D); z.append((*p,d))
    z=np.array(z); ex,ey=(G[i,0]-G[TG,0])*3600*np.cos(np.radians(G[TG,1])),(G[i,1]-G[TG,1])*3600; tr[name]=dict(trials=len(z),true_place=[round(float(ex),2),round(float(ey),2)],place_found_east=[round(float(z[:,0].mean()),2),round(float(z[:,0].std()),2)],place_found_north=[round(float(z[:,1].mean()),2),round(float(z[:,1].std()),2)],furthest_arcsec=round(float(np.hypot(z[:,0]-ex,z[:,1]-ey).max()),2),target_minus_near_star_chi2=[round(float(v)) for v in (z[:,2].min(),np.median(z[:,2]),z[:,2].max())])
out['trials']=tr; out['seen_target_minus_near_star_chi2']=round(float(c[it]-c[ib]),1)
k=np.array([(r['Q'],)+tuple(x) for r in R for x in r['check']]); out['check_stars']=dict(number=len(k),east_median=round(float(np.median(k[:,2])),2),north_median=round(float(np.median(k[:,3])),2),east_scatter=round(float(1.4826*np.median(np.abs(k[:,2]-np.median(k[:,2])))),2),north_scatter=round(float(1.4826*np.median(np.abs(k[:,3]-np.median(k[:,3])))),2))
json.dump(out,open('which_star.json','w'),indent=1); print(json.dumps(out))
