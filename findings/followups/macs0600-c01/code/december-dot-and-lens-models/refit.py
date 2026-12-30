"""refit.py: the rebuilt model with its main numbers set free (24 numbers against 52 images of 20 families with measured distance). Twelve starts, the best few say how well the magnification at the explosion is known."""
import numpy as np,sys,json,rebuilt as r; from scipy.optimize import least_squares
F=r.families(); GF=[4,5,6,7,8,9,10,11,12,13,14,19-4+4]   # galaxies left free (index in the list)
def build(p,turn):
    M=r.default(turn[1],turn[0]); S,W,E1,E2=M[2],M[3],M[0],M[1]
    S.update(s=1203*np.exp(p[0]),rc=74/r.KPC*np.exp(p[1]),e=1/(1+np.exp(-p[2]))*.7,t=p[3],x=S['x']+p[4],y=S['y']+p[5]); W.update(s=795*np.exp(p[6]),rc=93/r.KPC*np.exp(p[7]),e=1/(1+np.exp(-p[8]))*.7,t=p[9],x=W['x']+p[10],y=W['y']+p[11]); E1['s']*=np.exp(p[12]); E2['s']*=np.exp(p[13]); E1['e']=.3
    for k,i in enumerate((6,7,9,11,12,13,14,16,17,19)): M[i]['s']*=np.exp(p[14+k])
    return M
W0=np.array([.3,.7,2,3,3,3,.3,.7,2,3,6,6,.3,.3]+[.5]*10)
K=list(F); P=np.concatenate([F[k][1] for k in K]); FR=np.concatenate([np.full(len(F[k][1]),r.ratio(F[k][0])) for k in K]); ID=np.concatenate([np.full(len(F[k][1]),i) for i,k in enumerate(K)]); CN=np.bincount(ID)
def fun(p,turn,p0):
    "same as r.resid, all images in one go"
    M=build(p,turn); a=r.alpha(M,P[:,0],P[:,1]); B=P-FR[:,None]*np.c_[a]; J=r.jac(M,P[:,0],P[:,1],FR); q=np.minimum(np.sqrt(np.abs(1/(J[0]*J[3]-J[1]*J[2]))),8); b=np.c_[np.bincount(ID,B[:,0])/CN,np.bincount(ID,B[:,1])/CN]; return np.r_[((B-b[ID])*q[:,None]).ravel()/.5,(p-p0)/W0]
if __name__=='__main__':
    rng=np.random.default_rng(int(sys.argv[1]) if len(sys.argv)>1 else 1); out=[]
    for n in range(12):
        turn=((1,0),(-1,90))[n%2]; t=np.radians(turn[0]*-65.6+turn[1]); t2=np.radians(turn[0]*-.7+turn[1]); p0=np.zeros(24); p0[2]=np.log(.232/.7/(1-.232/.7)); p0[3]=t; p0[8]=np.log(.531/.7/(1-.531/.7)); p0[9]=t2; s=p0+rng.normal(size=24)*W0*(.35 if n>1 else 0)
        q=least_squares(fun,s,args=(turn,p0),loss='soft_l1',f_scale=2,max_nfev=60); M=build(q.x,turn); R=r.resid(M,F); a=np.concatenate([np.hypot(*v.T) for v in R.values()]); mu=[]
        for z in(2.4,2.9,3.1,9): J=r.jac(M,*r.SN,r.ratio(z)); mu.append(round(float(1/(J[0]*J[3]-J[1]*J[2])),2))
        ys=np.arange(-20,-60,-.25); J=r.jac(M,np.full(len(ys),-4.),ys,r.ratio(9)); det=J[0]*J[3]-J[1]*J[2]; c=ys[1:][(det[1:]*det[:-1])<0]
        out.append(dict(cost=q.cost,rms=float(np.sqrt((a**2).mean())),med=float(np.median(a)),mu=mu,crit9=[float(v) for v in c],p=q.x.tolist(),turn=turn)); print(n,turn,'cost %.0f rms %.2f median %.2f'%(q.cost,out[-1]['rms'],out[-1]['med']),'magnification at z 2.4, 2.9, 3.1, 9:',mu,'critical line (z 9) south of the galaxy at',c,flush=True)
        json.dump(out,open('refit.json','w'))
