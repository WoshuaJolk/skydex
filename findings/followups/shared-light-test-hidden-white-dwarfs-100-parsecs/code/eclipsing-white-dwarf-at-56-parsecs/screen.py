# blind eclipse search in ASAS-SN at the Gaia velocity period, every phase; then where the best dip lies against the predicted moments
import csv,json,os,sys,numpy as np
from concurrent.futures import ProcessPoolExecutor
SEQ=sorted((float(r['mass']),float(r['abs_g'])) for r in csv.DictReader(open('src/main_sequence.csv')))
OR={r['gaia_dr4']:r for r in csv.DictReader(open('src/orbits_100pc.csv'))}
NS={}
for r in csv.DictReader(open('nss.csv')):
    if r['semi_amplitude_primary'] and (r['source_id'] not in NS): NS[r['source_id']]=r
def star(s):
    o=OR[s]; d=1000/float(o['parallax_mas']); m=5*np.log10(d/10); g,k=float(o['g_mag'])-m,float(o['k_mag'])-m
    if k>4.5: M=10**sum(c*(k-7.5)**i for i,c in enumerate((-0.642,-0.208,-8.43e-4,7.87e-3,1.42e-4,-2.13e-4))); R=1.9515-.3520*k+.01680*k*k
    else: M=float(np.interp(-g,[-b for _,b in SEQ][::1],[a for a,_ in SEQ])); R=M**.9
    return M,R,d
def comp(m1,P,K,e,si=1.):
    f=1.0361e-7*K**3*P*(1-e*e)**1.5/si**3; m=.3
    for _ in range(300): m=(f*(m1+m)**2)**(1/3)
    return m
def orbit(s):
    n=NS[s]; f=lambda k:float(n[k] or 0); P,e,w=f('period'),f('eccentricity'),np.radians(f('arg_periastron')); Tp=936.875+f('t_periastron')
    def at(th): nu=th-w; E=2*np.arctan2(np.sqrt(1-e)*np.sin(nu/2),np.sqrt(1+e)*np.cos(nu/2)); return Tp+(E-e*np.sin(E))*P/2/np.pi
    M,R,d=star(s); K=f('semi_amplitude_primary'); m2=comp(M,P,K,e); a=((M+m2)*(P/365.25)**2)**(1/3)*215.03; return dict(P=P,eP=f('period_error'),e=e,Tfront=at(np.pi/2),Tbehind=at(3*np.pi/2),M=M,R=R,d=d,K=K,m2=m2,a=a,D=P/np.pi*np.arcsin(min(1,R/a)))
def data(s,band,fn=None):
    R=[r for r in csv.DictReader(l for l in open(fn or f'lc/{s}.csv') if l[0]!='#') if r['band']==band and r['detected']=='1']
    if len(R)<150: return None
    t=np.array([float(r['bjd']) for r in R])-2457000; f=np.array([float(r['flux']) for r in R]); e=np.array([float(r['flux_err']) for r in R]); c=np.array([r['camera'] for r in R]); q=np.isfinite(f)&(e>0); t,f,e,c=t[q],f[q],e[q],c[q]; m=np.array([np.median(f[c==k]) for k in c]) if len(c)<400 else np.select([c==k for k in np.unique(c)],[np.median(f[c==k]) for k in np.unique(c)]); g=e/m<.1; return t[g],(f/m)[g],(e/m)[g],c[g]
def base(t,c,P):
    yr=np.floor((t-1150)/365.25).astype(int); lab=np.array([f'{a}{b}' for a,b in zip(c,yr)]); cols=[(lab==u)*1. for u in np.unique(lab)]
    for y in np.unique(yr):
        k=yr==y
        if k.sum()>40: cols+=[k*h(2*np.pi*t/P) for h in(np.cos,np.sin)]
    cols+=[h(4*np.pi*t/P) for h in(np.cos,np.sin)]; return np.array(cols).T
def clean(t,f,e,c,P):
    A=base(t,c,P); s=np.hypot(e,.005); k=np.ones(len(t),bool)
    for it in range(12):  # flares cut at 4 sigma; dips only at 8 so that deep eclipses stay
        p=np.linalg.lstsq(A[k]/s[k,None],f[k]/s[k],rcond=None)[0]; r=(f-A@p)/s; x=1.4826*np.median(abs(r[k])); k=(r<4*x)&(r>-8*x)
    x=max(x,1e-3); return t[k],f[k],s[k]*x,A[k]
def prep(s,P,fn=None):
    B={}
    for b in('g','V'):
        d=data(s,b,fn)
        if d is None: continue
        t,f,sg,A=clean(*d,P); u=abs(A).sum(0)>0; W=A[:,u]/sg[:,None]; U,S,_=np.linalg.svd(W,full_matrices=False); Q=U[:,S>1e-8*S[0]]; y=f/sg; B[b]=(t,sg,y-Q@(Q.T@y),Q)
    return B
def one(B,P,Tc,D):
    G=0;o={}
    for b,(t,sg,y,Q) in B.items():
        x=(t-Tc)/P; bx=(abs(x-np.round(x))*P<D/2)/sg; n=int((bx>0).sum())
        if n<4: continue
        bx=bx-Q@(Q.T@bx); q=bx@bx
        if q<1e-9: continue
        d=-(bx@y)/q; G+=np.sign(d)*d*d*q; o[b]=(d,q**-.5,n)
    return G,o
def search(B,P,eP,D,T0,phases=None):
    tm=np.mean(np.concatenate([b[0] for b in B.values()])); half=max(abs(b[0]-tm).max() for b in B.values()); st=max(D/4/(half/P),1e-9); n=min(int(np.ceil(3*eP/st)),25); best=(-1e9,)
    N0=round((tm-T0)/P); al=[]
    for i in range(-n,n+1):
        p=P+i*(3*eP/n if n else 0); ph=np.arange(0,1,D/3/p) if phases is None else phases
        for h in ph:
            T=T0+N0*P+h*p; G,o=one(B,p,T,D*.85); al.append((G,p,h,o))
    return al
def run(s):
    try:
        o=orbit(s); B=prep(s,o['P'])
        if not B or not o['D']>0: return None
        al=search(B,o['P'],o['eP'],o['D'],o['Tfront']); G,p,h,ob=max(al,key=lambda x:x[0]); hb=((o['Tbehind']-o['Tfront'])/o['P'])%1
        far=[x[0] for x in al if min(abs((x[2]-h+.5)%1-.5),1)>.08]; dz=lambda c:((h-c+.5)%1-.5)
        return dict(o,s=s,gain=G,pbest=p,phase=h,behind=hb,off_front=dz(0.),off_behind=dz(hb),rest=max(far) if far else 0,depth={b:[round(100*v[0],2),round(100*v[1],2),v[2]] for b,v in ob.items()},trials=len(al),npts={b:len(v[0]) for b,v in B.items()},noise={b:round(float(100*np.median(v[1])),2) for b,v in B.items()})
    except Exception as x: return dict(s=s,err=repr(x)[:100])
if __name__=='__main__':
    L=[f[:-4] for f in sorted(os.listdir('lc')) if f[:-4] in NS]
    with ProcessPoolExecutor(9) as ex: R=[x for x in ex.map(run,L) if x]
    json.dump(R,open('screen.json','w')); print(len(L),'stars',len([r for r in R if 'err' not in r]),'searched',[r for r in R if 'err' in r][:4])
    for r in sorted((r for r in R if 'err' not in r),key=lambda r:-(r['gain']-r['rest']))[:32]: print(r['s'],'%.0fpc P %.4f M %.2f m2> %.2f | gain %.0f next %.0f | from front %+.3f, behind %+.3f |'%(r['d'],r['P'],r['M'],r['m2'],r['gain'],r['rest'],r['off_front'],r['off_behind']),r['depth'],'noise',r['noise'])
