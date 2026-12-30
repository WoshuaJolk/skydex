# largest wobble allowed at each period: circular orbit, planet in front of the star at the time of the dip. run: lim.py [test]
import csv,json,sys,os,numpy as np
T0=4223.88895; MS=.87
c=np.array([[float(x) for x in r] for r in list(csv.reader(open('cor.csv')))[1:]]); 
def night(t,v,e):
    k=np.floor(t+.2); u=np.unique(k); o=[]
    for x in u: m=k==x; w=1/(e[m]**2+4); o.append(((t[m]*w).sum()/w.sum(),(v[m]*w).sum()/w.sum(),w.sum()**-.5))
    return np.array(o).T
D={'CORALIE':night(c[:,0],c[:,2],c[:,3])}
if os.path.exists('cal.json'):
    R=[r for r in json.load(open('cal.json')) if r.get('use',True) and 'lamp' in r]; t=np.array([r['t'] for r in R]); v=np.array([r['star']-r['lamp'] for r in R]); e=np.array([np.hypot(r['estar'],r['elamp']) for r in R]); D['FEROS']=night(t,v,e)
def prep(names,D=D):
    t=np.concatenate([D[n][0] for n in names]); v=np.concatenate([D[n][1] for n in names]); e=np.concatenate([D[n][2] for n in names]); g=np.concatenate([[i]*len(D[n][0]) for i,n in enumerate(names)]); G=[]
    for i,n in enumerate(names):
        if n=='CORALIE': k=np.digitize(t,[-2728,-25]); k[g!=i]=9; G+=[(k==j)*1. for j in range(3)]
        else: G.append((g==i)*1.)
    # noise: robust scatter of each set, added to the errors
    s=np.zeros(len(t))
    for i in range(len(names)): m=g==i; q=1.4826*np.median(abs(v[m]-np.median(v[m]))); s[m]=max(q,v[m].std()*.9)
    return t,v,np.maximum(s,e),np.array(G).T
def scan(t,v,s,G,P):
    A=G/s[:,None]
    if G.shape[1]>=3:   # CORALIE periods: usual jumps already removed, may differ by 6.5 m/s each
        pr=np.zeros((3,G.shape[1])); pr[:,:3]=(np.eye(3)-1/3)/6.5; A=np.vstack([A,pr])
    y=np.r_[v/s,np.zeros(len(A)-len(v))]; Q=np.linalg.qr(A)[0]; r=y-Q@(Q.T@y); K=np.zeros(len(P)); E=np.zeros(len(P))
    for i in range(0,len(P),2000):
        x=-np.sin(2*np.pi*(t[None]-T0)/P[i:i+2000,None])/s; x=np.hstack([x,np.zeros((len(x),len(y)-len(t)))]); x=x-(x@Q)@Q.T; n=(x*x).sum(1); K[i:i+2000]=x@r/n; E[i:i+2000]=n**-.5
    return K,E
mj=lambda K,P:K/(28.4329*(P/365.25)**(-1/3)*MS**(-2/3))
if __name__=='__main__':
    al=np.load('allowed.npy'); P=al[:,0]; ok=(al[:,1]>0)&(P>67)
    for names in [['CORALIE']]+([['FEROS'],['CORALIE','FEROS']] if 'FEROS' in D else []):
        t,v,s,G=prep(names); K,E=scan(t,v,s,G,P); U=np.maximum(K,0)+3*E; print(names,len(t),'nights, noise used',sorted(set(s.round(1)))[:4])
        for lo,hi in((67,118),(145,175),(175,300),(300,600),(600,1000)):
            m=ok&(P>=lo)&(P<hi); 
            if m.any(): b=np.argmax(np.where(m,K/E,-9)); print('  P %d-%d: wobble error %.1f; upper limit (3 sigma) median %.1f, worst %.1f m/s = %.2f, worst %.2f MJ; best signal %.1f +- %.1f at %.1f d'%(lo,hi,np.median(E[m]),np.median(U[m]),U[m].max(),np.median(mj(U,P)[m]),mj(U,P)[m].max(),K[b],E[b],P[b]))
