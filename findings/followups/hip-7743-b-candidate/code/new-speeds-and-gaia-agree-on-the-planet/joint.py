# speeds and Gaia visits: does Gaia know the speed orbit? then one orbit with ranges
import csv,json,sys
import numpy as np, orbit as O, fitrv as F
from scipy.optimize import least_squares
from multiprocessing import Pool
d=O.reduce_epochs(list(csv.DictReader(open('ea.csv')))); sg=np.hypot(d['s'],.03); w=1/sg; B=O.base(d); S,C=np.sin(d['psi']),np.cos(d['psi'])
# K[m/s] = 29784.7 * a[au] * sin i / (P sqrt(1-e2))
def model(q,use='GR',dat=None):   # lnP e ph(periastron phase) w W i a[mas] ratio
    P,ec=np.exp(q[0]),q[1]; Tp=q[2]*P
    E=O.kepler(2*np.pi*(((d['t']-Tp)/P)%1),ec); X,Y=np.cos(E)-ec,np.sqrt(1-ec*ec)*np.sin(E); cw,sw=np.cos(q[3]),np.sin(q[3]); x=X*cw-Y*sw; y=X*sw+Y*cw; ci=np.cos(q[5])
    ea=np.sin(q[4])*x+np.cos(q[4])*ci*y; no=np.cos(q[4])*x-np.sin(q[4])*ci*y
    r=[]; yy=d['y'] if dat is None else dat; g=(yy-q[6]*(S*ea+C*no))*w; p=np.linalg.lstsq(B*w[:,None],g,rcond=None)[0]; r=g-(B*w[:,None])@p; plx=p[2]
    Et=O.kepler(2*np.pi*(((F.t-Tp)/P)%1),ec); nu=2*np.arctan2(np.sqrt(1+ec)*np.sin(Et/2),np.sqrt(1-ec)*np.cos(Et/2))
    K=q[7]*29784.7*q[6]/plx*np.sin(q[5])/(P*np.sqrt(1-ec*ec)); v=K*(np.cos(nu+q[3])+ec*cw); A=np.c_[F.old*1.,~F.old*1.]/F.e[:,None]; z=(F.v-v)/F.e; pp=np.linalg.lstsq(A,z,rcond=None)[0]
    return r,z-A@pp,K,plx,pp,p
def fit(free,starts,seed,P=(4.33,),dat=None):
    g=np.random.default_rng(seed); b=None
    for _ in range(starts):
        q=np.r_[np.log(g.choice(P)*g.normal(1,.02)),g.uniform(.02,.4),g.uniform(0,1),g.uniform(0,6.28,2),np.arccos(g.uniform(-1,1)),g.uniform(.05,.3),1.]
        f=lambda q:(lambda m:np.r_[m[0],m[1],0 if free else (q[7]-1)*1e4])(model(q,dat=dat))
        r=least_squares(f,q,bounds=([np.log(1),0,-9,-20,-20,-9,0,.05],[np.log(20),.85,9,20,20,9,3,9]),x_scale=[.03,.1,.1,.3,.3,.3,.05,.2],max_nfev=100)
        if b is None or r.cost<b.cost: b=r
    return b
def show(n,b):
    q=b.x; m=model(q); K,plx=m[2],m[3]; P=np.exp(q[0]); print('%s chi2 %.1f (Gaia %.1f of 86, speeds %.1f of 22) P %.3f e %.2f tilt %.0f a %.3f mas K %.1f ratio %.2f plx %.2f'%(n,2*b.cost,(m[0]**2).sum(),(m[1]**2).sum(),P,q[1],np.degrees(np.arccos(abs(np.cos(q[5])))),q[6],K,q[7],plx))
def gaiaonly(a):  # Gaia chi2 with P,e,Tp held at the speed orbit; 4 free numbers. dat = visits
    P,ec,ph,dat=a; A=np.hstack([B,O.orbit_cols(d,P,ec,ph*P)]); return O.lsq(A,dat,w)[1]
if __name__=='__main__':
    one=O.lsq(B,d['y'],w); print('Gaia: straight %.1f, bend %.1f, change of bend %.1f'%tuple(O.lsq(O.base(d,k),d['y'],w)[1] for k in(1,2,3)))
    r=F.fit1((4.33,)); P,ec,ph=r[2],r[3],r[5]; real=gaiaonly((P,ec,ph,d['y'])); print('speed orbit P %.3f e %.2f imposed on Gaia: chi2 %.1f'%(P,ec,real))
    # best clock of the speeds shifted in phase, and other periods
    print('periastron shifted by 0,.1,...,.9 of a turn:',[round(gaiaonly((P,ec,ph+k/10,d['y'])),1) for k in range(10)])
    print('other periods:',[(p,round(min(gaiaonly((p,0.,0.,d['y'])) for _ in(0,)),1)) for p in(1.5,2,2.5,3,3.5,4,4.33,5,6,7,9,12)])
    g=np.random.default_rng(1); res=d['y']-B@one[0]; sh=[]
    for _ in range(3000):
        k=g.permutation(len(res)); sh.append(gaiaonly((P,ec,ph,res[k]/sg[k]*sg))-O.lsq(B,res[k]/sg[k]*sg,w)[1])
    print('gain %.1f; shuffled visits: best gain %.1f of 3000'%(one[1]-real,-min(sh)))
    with Pool(8) as p:
        o=p.starmap(fit,[(True,5,s) for s in range(16)]+[(False,5,s) for s in range(16)]); a=min(o[:16],key=lambda b:b.cost); b=min(o[16:],key=lambda b:b.cost); show('size ratio free',a); show('tied',b); np.save('best.npy',np.array([a.x,b.x]))
