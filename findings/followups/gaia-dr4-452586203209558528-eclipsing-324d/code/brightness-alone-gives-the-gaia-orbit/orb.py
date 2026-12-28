"""Two limb-darkened discs on a Kepler orbit, fitted to the brightness only; then compared with the Gaia velocity orbit."""
import numpy as np,pandas as pd,ctypes,os,sys,multiprocessing as mp;from scipy.optimize import least_squares
H=os.path.dirname(os.path.abspath(__file__))+'/';L=ctypes.CDLL(H+'libtri.so');dp=ctypes.POINTER(ctypes.c_double);pt=lambda a:a.ctypes.data_as(dp);cd=ctypes.c_double;L.flux.argtypes=[ctypes.c_int,dp,cd,cd,dp,cd,cd,cd,dp]
D=pd.read_csv(H+'all.csv');BN=['ZTF-g','ASN-g','ASN-V','ZTF-r','Gaia-G'];D=D[D.src.isin(BN)&(D.e<.06)&(abs(D.r)<1)].copy();D['e']=np.maximum(D.e,.008);B=D.src.map({b:i for i,b in enumerate(BN)}).values;t,r,s=D.mjd.values,D.r.values,D.e.values.copy()
LT=np.array([0,0,1,2,2]);U=[(.95,-.10),(.80,.02),(.62,.12)]       # light ratio per colour: g V r/G; limb darkening of a 4600 K giant
R0=57936.375                                                       # J2017.5 in MJD
def kep(M,e):
    E=M+e*np.sin(M)
    for _ in range(12):E=E-(E-e*np.sin(E)-M)/(1-e*np.cos(E))
    return 2*np.arctan2(np.sqrt(1+e)*np.sin(E/2),np.sqrt(1-e)*np.cos(E/2)),1-e*np.cos(E)
def conj(P,Tp,e,w,front):   # time (mod P) when star 2 is in front (front=True) ; w of star 1, radians
    nu=(np.pi/2 if front else 1.5*np.pi)-w;E=2*np.arctan2(np.sqrt(1-e)*np.sin(nu/2),np.sqrt(1+e)*np.cos(nu/2));return Tp+P/2/np.pi*(E-e*np.sin(E))
def model(q,t=t,B=B):
    """P, mean of the two mid-times A and B, e cos w, e sin w, r1+r2, k=r2/r1, impact cos i, ln light ratio x3, zero points x5. A = star 1 hidden"""
    P,tA,c,d,S,k,ci=q[:7];e=np.hypot(c,d);w=np.arctan2(d,c)
    if not(0<e<.8 and .02<S<.5 and .1<k<10 and 0<=ci<.3):return np.full(len(t),9.)
    Tp=tA-(conj(P,0,e,w,True)+conj(P,0,e,w,False))/2;nu,rr=kep((2*np.pi*(t-Tp)/P+np.pi)%(2*np.pi)-np.pi,e);u=nu+w;sn=np.sin(u)*np.sqrt(1-ci*ci)
    o=np.zeros((len(t),7));o[:,0]=rr*np.sqrt(np.clip(1-sn**2,0,1))/215.032;o[:,2]=-np.sign(np.sin(u));f=np.ones(len(t));r1=S/(1+k)
    for j in range(3):
        m=LT[B]==j;l=np.full(m.sum(),np.exp(q[7+j]));g=np.zeros(m.sum());oo=np.ascontiguousarray(o[m]);L.flux(m.sum(),pt(oo),r1,r1*k,pt(l),0.,*U[j],pt(g));f[m]=g
    return -2.5*np.log10(np.maximum(f,.01))+q[10:15][B]
near=np.minimum(abs((t-58891.32+161.9)%323.82-161.9),abs((t-58788.68+161.9)%323.82-161.9))<16
for b in range(5):
    m=(B==b)&~near;s[B==b]*=max(np.sqrt(np.mean(np.clip(r[m]/s[m],-4,4)**2)),.7)
def res(q,m=slice(None)):
    z=(r[m]-model(q,t[m],B[m]))/s[m];return np.r_[z,(q[10:15])/.03,(q[7:10]-q[7:10].mean())/.5]
TM=(58891.32+58788.68)/2+161.91;SC=np.r_[.01,.05,.002,.03,.003,.05,.01,.1,.1,.1,[.002]*5]
def go(a):
    k,ci,d,lr=a;q=np.r_[323.82,TM,.29,d,.105,k,ci,lr,lr,lr,[0]*5];r_=least_squares(res,q,x_scale=SC,loss='soft_l1',f_scale=2,max_nfev=60,diff_step=2e-3);return r_.cost*2,r_.x,r_.jac
if __name__=='__main__':
    G=[(k,ci,d,lr) for k in(.65,1.05,1.5) for ci in(.005,.03) for d in(-.1,.1) for lr in(-.8,.0,.8)]
    with mp.Pool(10) as p:R=sorted(p.map(go,G,chunksize=1),key=lambda x:x[0])
    print('n',len(t),'near eclipses',near.sum());seen=[]
    for c,q,J in R:
        key=(round(c/2),round(q[5],1))
        if key in seen:continue
        seen.append(key);er=np.sqrt(np.diag(np.linalg.pinv(J.T@J)));e=np.hypot(q[2],q[3]);w=np.degrees(np.arctan2(q[3],q[2]))%360
        print('chi2 %.1f e %.3f w %.1f'%(c,e,w),' '.join('%s %.4f(%.4f)'%x for x in zip('P tA ecosw esinw r1+r2 k cosi lg lV lr'.split(),q[:10],er)),'zero',q[10:].round(3))
        if len(seen)==1:np.savetxt('orb.txt',q,fmt='%.10g');np.savetxt('orb_err.txt',er,fmt='%.4g')
        if len(seen)>7:break
    P,tp,e,w=323.7627,R0-51.937,.2891,np.radians(198.88);print('Gaia: star 1 hidden',(conj(P,tp,e,w,True)-58891.32+162)%P-162,'days from A;',(conj(P,tp,e,w,True)-58788.68+162)%P-162,'from B; star 2 hidden',(conj(P,tp,e,w,False)-58891.32+162)%P-162,'from A',(conj(P,tp,e,w,False)-58788.68+162)%P-162,'from B')
