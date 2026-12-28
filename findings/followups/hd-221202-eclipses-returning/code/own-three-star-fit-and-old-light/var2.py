"""Second set: blind fits from other starts, the free Gaia swing, and refits with resampled errors."""
from var import *;import fit
def zg(t,P=1562.125,Tp=694.7586,ec=.399,w=128.65,a=3.8402/12.051,inc=122.573):
    M=2*np.pi*(t+T0-2457936.875-Tp)/P;En=M.copy()
    for _ in range(50):En=En-(En-ec*np.sin(En)-M)/(1-ec*np.cos(En))
    nu=2*np.arctan2(np.sqrt(1+ec)*np.sin(En/2),np.sqrt(1-ec)*np.cos(En/2));return a*499.005/60*np.sin(np.radians(inc))*(1-ec*np.cos(En))*np.sin(nu+np.radians(w))
fit.SW=zg(TT)
def cs(a):
    nm,x,kind=a;x=x.copy();fr=list(range(18));W=np.ones(111);N0=0
    if kind=='sw':fr=list(range(19));f=lambda q:res(q,h,True)
    elif kind=='sw1':x[18]=1.;f=lambda q:res(q,h,True)
    elif kind=='blind':W[:84]=E.tess_sector.values<94;W[84:104]=np.repeat(SEC<94,2);f=lambda q:W*res(q,h)
    else:
        N0=np.random.default_rng(kind).normal(size=111)*np.sqrt(142/93);N0[84:104]/=1.24;N0[104:]=0;f=lambda q:res(q,h)-N0   # noise as large as the real scatter
    try:
        c,x,J=lm(f,x,SC,fr,40)
        cov=np.linalg.inv(J.T@J);s=np.sqrt(np.diag(cov))*SC[np.array(fr)]
    except Exception:return nm,1e9,x,0
    return nm,c,x,s
if __name__=='__main__':
    t0=time.time();V=json.load(open('var.json')) if 0 else __import__('json').load(open('var.json'));V={n:np.array(x) for n,c,x in V};b=V['best, restart'];C=[]
    J=[('swing free',b,'sw'),('swing = Gaia',b,'sw1'),('blind light pair',V['light pair 0.30+0.57'],'blind'),('blind second',V['second family'],'blind'),('blind best',b,'blind')]+[(f'noise {k}',b,k) for k in range(1,41)]
    with mp.Pool(10) as po:
        for nm,c,x,s in po.imap_unordered(cs,J):
            if c>1e8:print(nm,'failed');continue
            z=res(x,h,nm.startswith('swing'));tc,y,d,f=fc(x);g=lambda u:d[f&(abs(y-u)<.05)].mean();F=[g(u) for u in(2025.56,2026.3,2027.01,2027.5,2028.)];C.append((nm,c,x.tolist(),np.array(s).tolist(),F))
            if nm[0]!='n':print(f'{nm:18s} chi2 {c:.1f} times {(z[:84]**2).sum():.1f}, 2025-26 only {(z[:84][E.tess_sector.values>=94]**2).sum():.1f} of {(E.tess_sector.values>=94).sum()} |',np.round(F,2),x.round(4).tolist(),'swing err',round(s[-1],3) if len(s)==19 else '',flush=True)
            if time.time()-t0>95:break
        po.terminate()
    n=[c for c in C if c[0][0]=='n'];print(len(n),'noise refits',round(time.time()-t0));print('forecast mean',np.mean([c[4] for c in n],0).round(3),'sd',np.std([c[4] for c in n],0).round(3));print('par sd',dict(zip(N,np.std([c[2] for c in n],0).round(4).tolist())))
    __import__('json').dump(C,open('var2.json','w'))
