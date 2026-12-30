# swing of each star from all Gaia spectra stacked along the known orbit; error from 200 wrong orbits
import json,csv,io,os,sys,zipfile,numpy as np
from concurrent.futures import ProcessPoolExecutor
from scipy.stats import norm
C=299792.458; V=np.arange(-500,501,2.); LN=(850.036,854.444,866.452); AM=(.5,1.,.85); K=np.arange(-80,81,1.); W=np.arange(-30,31,2.)
def tmpl(w,v): x=w/(1+v/C); return -sum(a/(1+((x-l)/.09)**2)*.55+a*np.exp(-((x-l)/.05)**2/2)*.25 for a,l in zip(AM,LN))
def load(g):
    f=f'sp/{g}_EPOCH_SPECTRUM_RVS'; p=f'sp/{g}_EPOCH_PARAMETERS_RVS_SINGLE'
    if not(os.path.exists(f) and os.path.exists(p)): return None
    B={}
    for r in csv.DictReader(open(p)):
        try: B[r['transit_id']]=float(r['obs_time_rv'])+2455197.5
        except ValueError: pass
    try: z=zipfile.ZipFile(f)
    except zipfile.BadZipFile: return None
    t,CC,NN=[],[],[]
    for n in z.namelist():
        i=n.split('-')[-1][:-4]
        if i not in B or not np.isfinite(B[i]): continue
        d=np.genfromtxt(io.BytesIO(z.read(n)),delimiter=',',skip_header=1,usecols=(3,4,5)); w,q0,e=d.T; g_=np.isfinite(q0)&np.isfinite(e)&(e>0)&(w>847)&(w<869.5); w,q0,e=w[g_],q0[g_],e[g_]
        if len(w)<300: continue
        q=1/e**2
        for _ in range(3): m=(q0*q).sum()/q.sum(); q=q*(abs(q0-m)<5*e)
        r=q0-m; cc,nn=[],[]
        for v in V: T=tmpl(w,v); T=T-(T*q).sum()/q.sum(); cc.append((q*T*r).sum()); nn.append((q*T*T).sum())
        t.append(B[i]); CC.append(cc); NN.append(nn)
    return (np.array(t),np.array(CC),np.array(NN)) if len(t)>5 else None
def shape(x,t,P=None,dT=0):
    P=P or x['P']
    if x['kind']!='sb1': return np.sin(2*np.pi*(t-x['T0']-dT)/P)
    M=2*np.pi*(t-(2457936.875+x['Tp'])-dT)/P; e=x['e']; E=M.copy()
    for _ in range(20): E=M+e*np.sin(E)
    nu=2*np.arctan2(np.sqrt(1+e)*np.sin(E/2),np.sqrt(1-e)*np.cos(E/2)); w=np.radians(x['w']); return -(np.cos(nu+w)+e*np.cos(w))
def grid(d,ph,vc):
    t,CC,NN=d; s=np.zeros((len(W),len(K))); n=s.copy()
    for i in range(len(t)): v=(vc+W)[:,None]-K[None]*ph[i]; s+=np.interp(v,V,CC[i]); n+=np.interp(v,V,NN[i])
    return np.where(s>0,s*s/n/2,0)
def run(x):
    d=load(x['gaia'])
    if d is None: return dict(x,ok=0)
    s=d[1].sum(0); L=np.where(s>0,s*s/d[2].sum(0)/2,0); j=L.argmax(); vc=V[j]; sec=L[abs(V-vc)>60].max(); b=lambda L:K[L.max(0).argmax()]; G=grid(d,shape(x,d[0]),vc); k0=b(G); p=np.exp(G-G.max()).sum(0); p/=p.sum(); lo,hi=np.interp([.16,.84],np.cumsum(p),K); rng=np.random.default_rng(3); w=np.array([b(grid(d,shape(x,d[0],x['P']*(1+rng.uniform(-.2,.2)),rng.uniform(0,x['P'])),vc)) for _ in range(200)])
    sc=1.4826*np.median(abs(w-np.median(w))); return dict(x,ok=1,n=len(d[0]),v0=float(vc),lnL=float(L[j]),second=float(sec),k=float(k0),form=float((hi-lo)/2),wrong=float(sc),wrong_all=float(np.sqrt(np.mean(w**2))),big=float(np.mean(abs(w)>=abs(k0))),gain=float(G.max()-G[:,list(K).index(0)].max()))
if __name__=='__main__':
    T=json.load(open('targets.json'))
    with ProcessPoolExecutor(9) as ex: R=list(ex.map(run,T))
    json.dump(R,open('swing.json','w'))
    for x in R:
        if not x['ok']: print(x['kind'],x['id'],'no spectra'); continue
        print('%-6s %-26s n %d v0 %.0f lnL %.0f/%.0f | swing %+.0f, formal %.1f, wrong orbits %.1f (rms %.1f), share as large %.2f, gain %.1f%s'%(x['kind'],x['id'],x['n'],x['v0'],x['lnL'],x['second'],x['k'],x['form'],x['wrong'],x['wrong_all'],x['big'],x['gain'],' | true %.1f, v %.0f'%(x['K'],x.get('v',0)) if x['kind']=='sb1' else ''))
