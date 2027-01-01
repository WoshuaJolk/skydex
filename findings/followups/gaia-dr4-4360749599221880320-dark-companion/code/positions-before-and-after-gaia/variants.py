"""Companion mass with data left out, errors enlarged, or Gaia systematics left free"""
import json,sys,time;from concurrent.futures import ProcessPoolExecutor
from fitall import *
raw=raw_gaia();th=raw['th'];t=raw['t'];i=np.arange(len(t));Z=pub_ground(('ztf',));N=new()
def withsys(D):
    k=len(raw);X=np.column_stack([f(m*th) for m in(2,3,4) for f in(np.sin,np.cos)]+[np.nan_to_num(raw['cf'])-np.nanmean(raw['cf'])]);L=np.zeros((len(D.y),X.shape[1]));L[:k]=X;D.L=np.column_stack([D.L,L]);D.wid=np.r_[D.wid,[.5]*6,.3];return D
def infl(D,f):D.sig=np.where(D.isg,D.sig*f,D.sig);return D
V={'Gaia alone':lambda:joint(raw),'Gaia + new positions':lambda:joint(raw,[N]),'and the finding\'s ZTF':lambda:joint(raw,[N,Z]),'Gaia + VISTA + DECam':lambda:joint(raw,[new(['vista','dec'])]),'without VISTA':lambda:joint(raw,[new(skip=['vista'])]),'without DECam after 2020':lambda:joint(raw,[new(skip=['dec21','dec23','dec24','dec25'])]),'without DECam':lambda:joint(raw,[new(skip=['dec'])]),'without Pan-STARRS1 and VISTA':lambda:joint(raw,[new(['dec'])]),
'ground errors doubled':lambda:joint(raw,[new(infl=2.)]),'5 mas shared offset per survey':lambda:joint(raw,[new(ps1=5.,other=5.)]),'Gaia errors x 1.5':lambda:infl(joint(raw,[N]),1.5),'scan-angle and colour terms free':lambda:withsys(joint(raw,[N])),
'without first 6 transits':lambda:joint(raw[6:],[N]),'without last 6 transits':lambda:joint(raw[:-6],[N]),'odd transits':lambda:joint(raw[i%2==1],[N]),'even transits':lambda:joint(raw[i%2==0],[N]),'one field of view':lambda:joint(raw[raw['zeta']>0],[N]),'other field of view':lambda:joint(raw[raw['zeta']<0],[N]),'first 22 transits':lambda:joint(raw[:22],[N]),'last 22 transits':lambda:joint(raw[22:],[N])}
def go(a):
    k,sd=a;D=V[k]();s,l,acc=S.run(D,seed=sd,N=60,burn=14000,n=14000);m=np.exp(s[:,:,3]).ravel();P=np.exp(s[:,:,0]).ravel();q=lambda x:np.percentile(x,Q).round(3).tolist()
    if k in('Gaia + new positions','and the finding\'s ZTF'):np.savez(f"post_{'new' if k[0]=='G' else 'newz'}_{sd}.npz",s=s[::2],l=l[::2])
    return dict(fit=k,seed=sd,M=q(m),P=q(P),e=q(s[:,:,1]),tp=q(s[:,:,2]+2017.5),inc=q(np.degrees(np.arccos(s[:,:,4]))),plx=q(s[:,:,7]),p_lt5=float((m<5).mean()),p_lt3=float((m<3).mean()),drift=float(rhat(s)))
if __name__=='__main__':
    J=[(k,1) for k in V]+[('Gaia + new positions',2),("and the finding's ZTF",2)];part=int(sys.argv[1]);J=J[part::2];t0=time.time()
    with ProcessPoolExecutor(4) as p:
        R=[]
        for r in p.map(go,J):R.append(r);print(f"{r['fit'][:34]:34s} {r['seed']} M {' '.join('%.1f'%x for x in r['M'])} | P {' '.join('%.1f'%x for x in r['P'][1:4])} e {r['e'][2]:.2f} tp {r['tp'][2]:.2f} i {r['inc'][2]:.0f} plx {r['plx'][2]:.2f} <5 {r['p_lt5']:.4f} drift {r['drift']:.2f}",flush=True);json.dump(R,open(f'variants_{part}.json','w'))
    print(round(time.time()-t0),'s')
