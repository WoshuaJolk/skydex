"""jack.py: how firm is the magnification? (1) leave out one family of images after the other and fit again, (2) leave out all images within 40 arcsec of the explosion, (3) spread allowed by the fit itself, (4) stretch and direction that the model foretells for the arc, (5) the same fit with the cluster's small galaxies added (extras.py), four ways; the first four steps use the small galaxies too."""
import json,sys,numpy as np,extras as e,rebuilt as r,refit as f,many as m; from scipy.optimize import least_squares
R=json.load(open('refit.json')); R.sort(key=lambda q:q['cost']); b=R[0]; turn=tuple(b['turn']); p=np.array(b['p']); d=lambda q:np.degrees(q)
def jac(M,z): return [float(v) for v in r.jac(M,*r.SN,r.ratio(z))]
def mu(M,z): J=jac(M,z); return 1/(J[0]*J[3]-J[1]*J[2])
P0,FR0,ID0,CN0=f.P,f.FR,f.ID,f.CN; dist=np.hypot(P0[:,0]-r.SN[0],P0[:,1]-r.SN[1]); print('nearest images of the paper to the explosion, arcsec:',np.round(np.sort(dist)[:6],1))
t=np.radians(turn[0]*-65.6+turn[1]); t2=np.radians(turn[0]*-.7+turn[1]); p0=np.zeros(24); p0[2]=np.log(.232/.7/(1-.232/.7)); p0[3]=t; p0[8]=np.log(.531/.7/(1-.531/.7)); p0[9]=t2
def run(keep):
    ids=np.unique(ID0[keep]); k=keep&np.isin(ID0,[i for i in ids if keep[ID0==i].sum()>1]); u,ID=np.unique(ID0[k],return_inverse=True); f.P,f.FR,f.ID,f.CN=P0[k],FR0[k],ID,np.bincount(ID); q=least_squares(f.fun,p,args=(turn,p0),loss='soft_l1',f_scale=2,max_nfev=40); return q,k.sum()
full=np.ones(len(P0),bool); T={}; OUT={}
def spiral(L): return L[[min(np.hypot(q[0]-a,q[1]-b) for a,b in((31.8,-46.2),(-17.6,-59.2),(25.3,-31.8)))>1.5 for q in L]]
for name,L in(('none',None),('all 34',e.make()),('all, without the three spirals',spiral(e.make())),('without spirals, half the mass',spiral(e.make(scale=.5))),('without spirals, 1.5 times the mass',spiral(e.make(scale=1.5))),('without spirals, and the near red galaxy as if a member',spiral(e.make(near=True)))):
    best=None
    for q0 in(p,np.array(R[1]['p']) if R[1]['turn']==R[0]['turn'] else p*0+p0):
        e.NOW[0]=L; q=least_squares(f.fun,q0,args=(turn,p0),loss='soft_l1',f_scale=2,max_nfev=60)
        if best is None or q.cost<best.cost: best=q
    M=f.build(best.x,turn); rr=np.concatenate([np.hypot(*v.T) for v in r.resid(M,f.F).values()]); A=r.alpha(M,m.GX,m.GY); im=[len(m.images(M,r.SN,z,A)[1]) for z in(2.4,2.9,3.1)]; mm=[round(mu(M,z),2) for z in(2.4,2.9,3.1)]; T[name]=best.x; OUT[name]=dict(cost=best.cost,rms=float(np.sqrt((rr**2).mean())),median=float(np.median(rr)),mu=mm,images=im)
    print('small galaxies: %-55s cost %.1f, miss %.2f (median %.2f) arcsec, magnification at 2.4, 2.9, 3.1:'%(name,best.cost,OUT[name]['rms'],OUT[name]['median']),mm,'images',im,flush=True)
json.dump(OUT,open('small.json','w'))
SEL='all, without the three spirals'; e.NOW[0]=spiral(e.make()); p=T[SEL]; print('from here on:',SEL)
o=[]
for i in range(len(CN0)):
    q,n=run(ID0!=i); M=f.build(q.x,turn); o.append(mu(M,2.9)); print('without family',f.K[i],'(%d images, nearest %.0f arcsec): magnification %.2f'%(CN0[i],dist[ID0==i].min(),o[-1]),flush=True)
o=np.array(o); n=len(o); print('jackknife: %.2f to %.2f, error %.2f'%(o.min(),o.max(),np.sqrt((n-1)/n*((o-o.mean())**2).sum())))
for rad in(25,40,60): q,n=run(dist>rad); M=f.build(q.x,turn); print('without all images within',rad,'arcsec (%d left):'%n,'%.2f'%mu(M,2.9),flush=True)
q,n=run(np.ones(len(P0),bool)); C=np.linalg.inv(q.jac.T@q.jac); g=np.random.default_rng(2); S=g.multivariate_normal(q.x,C,400); m=np.array([mu(f.build(s,turn),2.9) for s in S]); print('spread from the fit, 68 and 95 in 100:',np.round(np.quantile(m,[.16,.5,.84]),2),np.round(np.quantile(m,[.025,.975]),2))
for z in(2.4,2.9,3.1):
    J=jac(f.build(q.x,turn),z); A=np.linalg.inv(np.array([[J[0],J[1]],[J[2],J[3]]])); w,v=np.linalg.eigh((A+A.T)/2); k=np.argmax(abs(w)); a=v[:,k]; print('z',z,'stretch along %.2f, across %.2f; long direction: angle from north to east %.0f degrees'%(w[k],w[1-k],np.degrees(np.arctan2(-a[0],a[1]))%180))
