# all bands together: one period, one time, one length; free depth per band. then white dwarf temperature and tilt
import json,numpy as np
import asas,ecl2
from shape import trap,res
from geo import geo
from concurrent.futures import ProcessPoolExecutor
O=json.load(open('rv.json'))['J2150']; P0,Ta=O['P'],O['Ta']; Tc=Ta+.75*P0; EP=3000.; N0=round((EP-Tc)/P0); Tc+=N0*P0
B={}
for b in('g','V'):
    t,f,e,c=asas.data(b); A,s,k,_=asas.clean(t,f,e,c); B['ASAS-SN '+b]=(t[k],f[k],s,A,5.)
for b,L in ecl2.S.items():
    t,m,g=ecl2.prep(L); f=10**(-.4*(m-np.median(m))); A=ecl2.design(t,g,np.zeros(len(t)))[:,:-1]; x=(t-Tc)/P0; inn=abs(x-np.round(x))*P0<.6*ecl2.D; k=np.ones(len(t),bool)
    for _ in range(8): q=k&~inn; c=np.linalg.lstsq(A[q],f[q],rcond=None)[0]; r=f-A@c; sd=1.4826*np.median(abs(r[q])); sd=max(sd,r[q].std()); k=(abs(r)<4*sd)|inn
    # a column that is empty after cutting is dropped
    u=abs(A[k]).sum(0)>0; B[b]=(t[k],f[k],np.full(k.sum(),sd),A[k][:,u],1.5)
R={b:(*res(A,f,s),) for b,(t,f,s,A,i) in B.items()}
def one(x,b):
    dt,dP,w=x; t,f,s,A,ing=B[b]; T=(t-Tc-dt/1440); PP=P0+dP*1e-6; z=T-np.round(T/PP)*PP; bx=np.clip((w/2+ing/2-abs(z)*1440)/ing,0,1)/s; y,Q=R[b]; bx=bx-Q@(Q.T@bx); q=bx@bx; return ((bx@y)**2/q,-(bx@y)/q,q**-.5) if q>1e-9 else (0,0,1)
def tot(x): return sum(one(x,b)[0]*(1 if one(x,b)[1]>0 else 0) for b in B)
if __name__=='__main__':
    gr=[(a,p,w) for a in np.arange(1,10,.5) for p in np.arange(-.3,1.01,.05) for w in np.arange(26,41,1.)]
    with ProcessPoolExecutor(9) as ex: G=np.array(list(ex.map(tot,gr,chunksize=60)))
    g=np.array(gr); w=np.exp((G-G.max())/2); w/=w.sum(); m=(w[:,None]*g).sum(0); sd=np.sqrt((w[:,None]*(g-m)**2).sum(0)); x=g[G.argmax()]
    print('gain in chi2 %.0f for %d bands; shift %.1f+-%.1f min at BTJD 3000, period change %.2f+-%.2f e-6 d, length %.1f+-%.1f min'%(G.max(),len(B),m[0],sd[0],m[1],sd[1],m[2],sd[2])); Pn=P0+m[1]*1e-6; print('eclipse times: BJD %.4f+-%.4f + n x %.7f+-%.7f d; velocity-only prediction error there %.1f min'%(2457000+Tc+m[0]/1440,sd[0]/1440,Pn,sd[1]*1e-6,1440*np.hypot(O['eTa'],(EP-Ta)/P0*O['eP'])))
    D={b:one(m,b) for b in B}
    for b,(c,d,e) in D.items(): print('  %-10s %5d points, depth %.2f +- %.2f %%'%(b,len(B[b][0]),100*d,100*e))
    # null: same search centred on 60 other orbit phases for all bands together
    rng=np.random.default_rng(1); nul=[max(tot((h*P0*1440+s,m[1],q)) for s in(-4,0,4) for q in(22,30,38)) for h in np.linspace(.12,.88,60)]; print('  same search at 60 other phases: largest gain %.0f, median %.0f; without ASAS-SN at the true phase %.0f'%(max(nul),np.median(nul),sum(D[b][0] for b in D if 'ASAS' not in b)))
    # temperature
    def tab(M): 
        r=[l.split() for l in open(f'wd/T_{M:.2f}')][2:]; o=[]
        for l in r:
            try: v=[float(z) for z in l]
            except ValueError: break
            if o and v[0]<=o[-1][0]: break
            o.append(v)
        return np.array(o)
    h=open('wd/T_0.65').read().splitlines()[1].replace('log g','logg').split(); ig=[i for i,z in enumerate(h) if z=='g']; ir=[i for i,z in enumerate(h) if z=='r']; C={'ASAS-SN g':(ig[0],14.77),'ASAS-SN V':(h.index('V'),14.02),'ZTF g':(ig[1],14.60),'ZTF r':(ir[1],13.25),'Gaia BP':(h.index('G3_BP'),14.24),'Gaia G':(h.index('G3'),12.78),'Gaia RP':(h.index('G3_RP'),11.607)}; mod=5*np.log10(1000/25.838/10)
    for M in(.6,.65,.7):
        T=tab(M); te=np.arange(3500,9001,10.); X=np.zeros(len(te)); pr={}
        for b,(j,ms) in C.items(): dep=10**(-.4*(np.interp(te,T[:,0],T[:,j])+mod-ms)); X+=((D[b][1]-dep)/np.hypot(D[b][2],.1*dep))**2; pr[b]=dep
        k=X.argmin(); ok=te[X<X.min()+1]; print('  white dwarf %.2f: %d K (%d-%d), chi2 %.1f for %d bands; expected depths %s; NUV mag then %.2f (seen 19.93), age %.1f Gyr'%(M,te[k],ok.min(),ok.max(),X.min(),len(C),{b:round(100*v[k],2) for b,v in pr.items()},np.interp(te[k],T[:,0],T[:,h.index('NUV')])+mod,np.interp(te[k],T[:,0],T[:,-1])/1e9))
    # tilt from length, with 4% error on the red dwarf's radius
    sky=np.load('w_J2150/i.npy'); inc=np.random.default_rng(2).choice(sky,40000); rf=1+.04*rng.normal(size=40000); I=np.arange(50,90.01,.1); gg=[geo('J2150',O,i) for i in I]; a=np.interp(inc,I,[z['a'] for z in gg]); m2=np.interp(inc,I,[z['m2'] for z in gg]); Rr=.418*rf; h2=Rr**2-(a*np.cos(np.radians(inc)))**2; L=np.where(h2>0,P0/np.pi*1440*np.arcsin(np.sqrt(np.clip(h2,0,None))/a/np.sin(np.radians(inc))),0); wt=np.interp(L,np.unique(g[:,2]),[w[g[:,2]==u].sum() for u in np.unique(g[:,2])],left=0)*(L>0); k=rng.choice(40000,8000,p=wt/wt.sum()); print('  tilt',np.round(np.percentile(inc[k],[2.5,16,50,84,97.5]),1).tolist(),'companion',np.round(np.percentile(m2[k]*(1+rng.normal(size=8000)*.045),[2.5,16,50,84,97.5]),3).tolist())
