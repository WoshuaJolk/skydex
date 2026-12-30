# orbit against activity: likelihood with free instrument zero points, white jitter per spectrograph and rotation noise (exponential, 10 d)
import csv,sys,numpy as np
from scipy.optimize import minimize
from concurrent.futures import ProcessPoolExecutor
def load(sel):
    R=[r for r in csv.DictReader(open('all.csv')) if r['inst'] in sel]
    g=lambda k:np.array([float(r[k]) for r in R]); I=np.array([r['inst'] for r in R]); return I,g('bjd')-2457936.875,g('rv_ms'),g('err_ms'),g('fwhm_ms'),g('S')
H=('H03','H15'); C=('C98','C07','C14'); PAP=('H03','H15','COR07TER','COR14TER','COR14DRS'); ALL=PAP+C
TIE={('C98','C07'):(47.5,9),('C07','C14'):(1.2,9)}
def design(I,t,extra,ins):
    X=[(I==i)*1. for i in ins]; return np.c_[tuple(X+extra)] if extra else np.array(X).T
def like(th,I,t,v,e,X,ins,tie):
    a,jh,jc=np.exp(np.clip(th,-5,5)); j=np.where(np.char.startswith(I,'H'),jh,jc)
    K=np.diag(e**2+j**2)+a*a*np.exp(-abs(t[:,None]-t)/10); L=np.linalg.cholesky(K); y=np.linalg.solve(L,v); Z=np.linalg.solve(L,X); ld=2*np.log(np.diag(L)).sum()
    if tie:
        for (p,q),(d,s) in TIE.items():
            if p in ins and q in ins: r=np.zeros(X.shape[1]); r[ins.index(p)]=-1; r[ins.index(q)]=1; Z=np.vstack([Z,r/s]); y=np.r_[y,d/s]
    b,*_=np.linalg.lstsq(Z,y,rcond=None); r=y-Z@b; pr=((th-np.log([4,3,5]))**2/2/1.0).sum()
    return -.5*(r@r)-.5*ld-pr,b,np.linalg.pinv(Z.T@Z)
def best(I,t,v,e,X,ins,th0=(1.4,1,1.6),tie=True):
    f=lambda th:-like(th,I,t,v,e,X,ins,tie)[0]; o=minimize(f,th0,method='Nelder-Mead',options=dict(xatol=.02,fatol=.01,maxiter=250)); L,b,cv=like(o.x,I,t,v,e,X,ins,tie); return L,b,cv,o.x
def wave(t,P): return [np.cos(2*np.pi*t/P),np.sin(2*np.pi*t/P)]
def proxies(I,fw,S,kind):
    # line width change scaled to one resolution (CORALIE lines are wider): centre per spectrograph
    if kind is None: return []
    x=fw.copy() if kind=='fwhm' else S.copy()
    for i in set(I): x[I==i]-=np.nanmean(x[I==i])
    if kind=='fwhm': x=np.where(np.char.startswith(I,'H'),x,x*8.75/7.55)
    return [np.nan_to_num(x)]
PG=np.geomspace(700,9000,40)
def run(a):
    sel,kind,P,tie=a; I,t,v,e,fw,S=load(sel); ins=[i for i in ALL if i in set(I)]; v=v-23180
    ex=proxies(I,fw,S,kind); X=design(I,t,ex+(wave(t,P) if P else []),ins); L,b,cv,th=best(I,t,v,e,X,ins,tie=tie); n=len(ins)
    r=dict(L=L,P=P,th=np.exp(th),slope=(b[n],cv[n,n]**.5) if ex else None)
    if P: c,s=b[-2:]; K=np.hypot(c,s); g=np.array([c,s])/K; r.update(K=K,eK=np.sqrt(g@cv[-2:,-2:]@g),peak=np.arctan2(s,c)/2/np.pi*P)
    return r
if __name__=='__main__':
    sets={'HARPS':H,'paper data':PAP,'archive (HARPS+CORALIE 1999-2024)':H+C,'all':ALL}
    with ProcessPoolExecutor(9) as p:
        for nm,sel in sets.items():
            kinds=[None,'fwhm']+(['S'] if nm in('HARPS','archive (HARPS+CORALIE 1999-2024)') else [])
            J=[(sel,k,P,True) for k in kinds for P in (None,4650.,*PG)]; R=list(p.map(run,J)); n=len(load(sel)[0]); print('\n##',nm,'n',n); L0=R[0]['L']
            for i,k in enumerate(kinds):
                q=R[i*42:(i+1)*42]; f=lambda r:'dlnL %.1f'%(r['L']-L0)+(' slope %.3g+-%.2g'%r['slope'] if r['slope'] else '')+(' K %.1f+-%.1f P %.0f peak %.0f'%(r['K'],r['eK'],r['P'],r['peak']) if r['P'] else '')+' noise(rot,H,C) '+str(np.round(r['th'],1))
                print(k,'| no planet:',f(q[0])); print('    P=4650:',f(q[1])); print('    best P:',f(max(q[2:],key=lambda r:r['L'])))
