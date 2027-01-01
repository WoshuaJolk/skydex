"""Predictions from Gaia alone at the epochs of the new images, saved BEFORE measuring them. Draws include all linear-term uncertainty."""
import hashlib,sys;from core import *
T=np.array([2010.60,2013.348,2014.573,2015.167,2019.43,2019.64,2021.42,2023.07,2023.54,2024.085,2024.62,2025.085,2025.395]);NM=['vista10','dec13','dec14','dec15','dec19a','dec19b','dec21','dec23a','dec23b','dec24a','dec24b','dec25a','dec25b']
def draws(D,T,seed=5,n=4000,post=('post_gaia_1.npz','post_gaia_2.npz'),models=('straight','acceleration','sudden','orbit')):
    """{model: (n, 2, len(T)) offsets east/north from RA0, DE0}"""
    rng=np.random.default_rng(seed);t=T-2017.5;o,z=np.ones(len(T)),np.zeros(len(T));pa,pd_=pf(T);nl=D.L.shape[1]
    def lin(x,xT_e,xT_n,m):                      # linear model with fixed columns x: m draws
        _,q,C=lsq(D,x,True);b=rng.multivariate_normal(q,C,m);B=np.r_[:4,nl:len(q)];b=b[:,B];return np.stack([b@np.column_stack([o,z,t,z,pa,xT_e]).T,b@np.column_stack([z,o,z,t,pd_,xT_n]).T],1)
    R={}
    e0=np.zeros((len(T),0))
    if 'straight' in models:R['straight']=lin(None,e0,e0,n)
    if 'acceleration' in models:R['acceleration']=lin(xpoly(D,2),xpoly(D,2,t,o,z),xpoly(D,2,t,z,o),n)
    if 'sudden' in models:
        g=np.arange(-2.3,2.3,.02);w=[]
        for k in g:c,q,C=lsq(D,xkink(D,k),True);w.append(-.5*c+.5*np.linalg.slogdet(C)[1])
        w=np.exp(np.array(w)-max(w));w/=w.sum();m=rng.multinomial(n,w);R['sudden']=np.concatenate([lin(xkink(D,k),xkink(D,k,t,o,z),xkink(D,k,t,z,o),j) for k,j in zip(g,m) if j])
        R['sudden_t']=np.repeat(g,m)+2017.5
    if 'orbit' in models:
        th=np.concatenate([np.load(f)['s'].reshape(-1,9) for f in post]);th=th[rng.choice(len(th),n)];r=D.y-signal(th,D);iv=1/(D.sig**2+np.exp(th[:,8])[:,None]**2*D.isg);iw=np.diag(1/np.array(D.wid,float)**2)
        H=np.einsum('ni,ij,ik->njk',iv,D.L,D.L)+iw;b=np.einsum('ni,ni,ij->nj',iv,r,D.L);C=np.linalg.inv(H);m=np.einsum('njk,nk->nj',C,b)+np.einsum('njk,nk->nj',np.linalg.cholesky(C),rng.normal(size=b.shape))
        R['orbit']=np.stack([signal(th,Data(t,o,z,pa,0,0,0,0,0))+m[:,[0]]+m[:,[2]]*t,signal(th,Data(t,z,o,pd_,0,0,0,0,0))+m[:,[1]]+m[:,[3]]*t],1);R['orbit_th']=th
    return R
if __name__=='__main__':
    assert not os.path.exists('meas'),'images already measured'
    D=joint(raw_gaia());R=draws(D,T);_,b=lsq(D);t=T-2017.5;pa,pd_=pf(T);ref=np.stack([b[0]+b[2]*t+b[4]*pa,b[1]+b[3]*t+b[4]*pd_]);rows=[]
    for m in('straight','acceleration','sudden','orbit'):
        v=R[m]-ref
        for i,k in enumerate(NM):rows.append((m,k,T[i],*np.percentile(v[:,0,i],[16,50,84]).round(2),*np.percentile(v[:,1,i],[16,50,84]).round(2)))
    P=pd.DataFrame(rows,columns='model epoch t E16 E50 E84 N16 N50 N84'.split());P.to_csv('prediction_frozen.csv',index=False);np.savez_compressed('prediction_frozen.npz',T=T,ref=ref,**R);print('sha256',hashlib.sha256(open('prediction_frozen.csv','rb').read()).hexdigest()[:16]);print('Gaia straight path used as reference: pm',b[2:4].round(3),'plx',b[4].round(3))
    for m in P.model.unique():print(m);print(P[P.model==m].drop(columns='model').to_string(index=False))
