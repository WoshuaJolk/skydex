"""How far do the clock errors of the individual light curves move the reference transit time of a discovery paper?

Fits one transit model (shape tied to the printed values, free T0, P, per-night baselines, dilution of the survey photometry)
to all light curves of a paper as printed, compares the result with the printed T0, and propagates the time offset measured for
each data set (dT0 = sum f_k * offset_k; f_k = share of data set k in T0, from the fit's own normal equations).
Usage: joint_t0.py TABLE.pkl params.csv offsets.csv OUT.csv SHARES.csv [planet ...]
Also writes SHARES_times.csv: one mid-time per follow-up light curve on the printed clock.
params.csv: planet,P,T0,eT0,rp,a,b,teff ; offsets.csv: planet,night,inst,offset,status (night=-1: survey)."""
import sys,warnings,numpy as np,pandas as pd,batman; warnings.filterwarnings('ignore')
from scipy.optimize import least_squares
def model(x,rp,a,b,u,P,exp,ss):
    p=batman.TransitParams(); p.t0=0;p.per=P;p.rp=rp;p.a=a;p.inc=np.degrees(np.arccos(np.clip(b/a,0,1)));p.ecc=0;p.w=90;p.limb_dark='quadratic';p.u=u
    g=np.linspace(-.1*P if P<10 else -.6,.1*P if P<10 else .6,4001); f=batman.TransitModel(p,g,supersample_factor=ss,exp_time=exp).light_curve(p); return np.interp(x,g,f)
def survey(s): return s.str.contains('^HS|HATSouth|HATNet')
def fit(d,q):
    sv=survey(d.inst).values; P0,T0,rp0,a0,b0=q.P,q['T0'],q.rp,q.a,q.b; teff=q.teff if q.teff==q.teff else 5700
    key=np.where(sv,d.inst+'|survey',d.night.astype(int).astype(str)+'|'+d.inst+'|'+d.filt); ks,ki=np.unique(key,return_inverse=True); isv=np.array(['|survey' in k for k in ks]); nk=len(ks)
    t=d.t.values-T0; y=10**(-.4*d.mag.values); u0={'g':(.55,.2),'r':(.38,.27),'i':(.3,.27),'z':(.23,.28)}; band=np.array([{'g':'g','r':'r','R':'r','Rc':'r','i':'i'}.get(f,'z') for f in d.filt]); 
    if teff<4500: u0={k:(v[0]+.05,v[1]+.1) for k,v in u0.items()}
    s=d.err.where(d.err>0,.01).values.copy(); mid=np.array([t[ki==k].mean() for k in range(nk)])
    def lc(v,tt):
        T,P,rp,a,b=v[0],P0*(1+v[1]),v[2],v[3],v[4]; x=(tt-T+P/2)%P-P/2; f=np.empty(len(x))
        for B in set(band):
            m=(band==B)&~sv; 
            if m.any(): f[m]=model(x[m],rp,a,b,u0[B],P,150/86400.,3)
            m=(band==B)&sv
            if m.any(): f[m]=model(x[m],rp,a,b,u0[B],P,270/86400.,5)
        return f
    def full(v,tt):
        f=lc(v,tt); dil=np.ones(nk); dil[isv]=v[5:5+isv.sum()]; f=1+(f-1)*dil[ki]
        # baselines by linear least squares per data set
        out=np.empty(len(f)); 
        for k in range(nk):
            m=ki==k; w=1/s[m]**2; X=np.c_[f[m]] if isv[k] else np.c_[f[m],f[m]*(t[m]-mid[k])*10]; c=np.linalg.solve((X.T*w)@X,(X.T*w)@y[m]); out[m]=X@c
        return out
    def res(v): return np.r_[(y-full(v,t))/s,(v[2]-rp0)/(.02*rp0),(v[3]-a0)/(.03*a0),(v[4]-b0)/.06,(v[5:]-.9)/.15]
    v=np.r_[0,0,rp0,a0,b0,np.full(isv.sum(),.9)]; sc=np.r_[1e-3,1e-6,.01,.3,.1,np.full(isv.sum(),.1)]
    keep=np.ones(len(t),bool)
    for it in range(3):
        r=y-full(v,t)
        for k in range(nk): m=ki==k; g=1.4826*np.median(abs(r[m]-np.median(r[m]))); s[m]=g; 
        s=np.where(abs(r)>5*s,1e3,s)
        o=least_squares(res,v,x_scale=sc,bounds=(np.r_[-.05,-1e-3,.001,1.5,0,np.full(isv.sum(),.2)],np.r_[.05,1e-3,.3,60,1.1,np.full(isv.sum(),1.3)]),max_nfev=25); v=o.x
    # response of T0 to a time shift of each point
    J=o.jac; C=np.linalg.inv(J.T@J); h=20/86400.; n=len(t); dres=np.zeros(J.shape[0])
    f1=full(v,t+h); f0=full(v,t-h); dres[:n]=(f1-f0)/(2*h)/s   # -d(res)/dt_i
    share=np.array([(C@(J[:n][ki==k].T@ (dres[:n][ki==k])))[0] for k in range(nk)])
    # single transit time of every follow-up light curve (shape fixed to the joint fit)
    N=[]; P=P0*(1+v[1]); g=np.arange(-40,40.1,1.)/1440
    for k in range(nk):
        if isv[k]:   # survey photometry: one mean time at the mean epoch, period held
            m=(ki==k)&(s<100); E=np.round((t[m].mean()-v[0])/P); x=(t[m]-v[0]+P/2)%P-P/2; B={'g':'g','r':'r','R':'r','Rc':'r','i':'i'}.get(d.filt.values[m][0],'z'); dk=v[5+int(isv[:k].sum())]
            def chs(dT): f=1+(model(x-dT,v[2],v[3],v[4],u0[B],P,270/86400.,5)-1)*dk; w=s[m]**-2; c=(w*f*y[m]).sum()/(w*f*f).sum(); return (w*(y[m]-c*f)**2).sum()
            c=np.array([chs(q) for q in g]); i=int(np.argmin(c))
            if 1<=i<len(g)-1: h=1/1440.; cur=(c[i+1]-2*c[i]+c[i-1])/h/h; N.append((ks[k],int(E),T0+v[0]+E*P+g[i]+.5*h*(c[i-1]-c[i+1])/(c[i-1]-2*c[i]+c[i+1]),(2/cur)**.5*86400*max(1,(c[i]/m.sum())**.5),1.,int(m.sum()),99,99))
            continue
        m=(ki==k)&(s<100); x=t[m]; yy=y[m]; ss=s[m]; E=np.round((x.mean()-v[0])/P); B={'g':'g','r':'r','R':'r','Rc':'r','i':'i'}.get(ks[k].split('|')[2],'z')
        def chi(dT):
            f=model(x-v[0]-E*P-dT,v[2],v[3],v[4],u0[B],P,150/86400.,3); w=1/ss; X=np.c_[f,f*(x-mid[k])*10]*w[:,None]; c,*_=np.linalg.lstsq(X,yy*w,rcond=None); r=yy*w-X@c; return r@r,r
        c=np.array([chi(q)[0] for q in g]); i=int(np.argmin(c)); 
        if not 1<=i<len(g)-1: continue
        h=1/1440.; a,b0_,d_=chi(g[i]-h)[0],chi(g[i])[0],chi(g[i]+h)[0]; cur=(a-2*b0_+d_)/h/h; dT=g[i]+.5*h*(a-d_)/(a-2*b0_+d_); e=(2/cur)**.5*max(1,(b0_/max(1,len(x)-3))**.5); r=chi(dT)[1]
        nb=max(2,int(round(600/86400/max(5e-5,np.median(np.diff(np.unique(x))))))); M=len(r)//nb; o=np.argsort(x); beta=max(1,np.std(r[o][:M*nb].reshape(M,nb).mean(1))*nb**.5*((M-1)/M)**.5/np.std(r)) if M>4 else 1.
        N.append((ks[k],int(E),T0+v[0]+E*P+dT,e*86400*beta,beta,len(x),((x-v[0]-E*P-dT)<-.03).sum(),((x-v[0]-E*P-dT)>.03).sum()))
    return v[0]*86400,C[0,0]**.5*86400,ks,share,ki,N,P,len(t),np.array([ (s[ki==k]<100).sum() for k in range(nk)])
def main(a):
    D=pd.read_pickle(a[0]); Q=pd.read_csv(a[1]).set_index('planet'); O=pd.read_csv(a[2]); out=[];sh=[];nt=[]
    for p in (a[5:] or Q.index):
        q=Q.loc[p]; d=D[(D.planet==p)&(D.system.str.rstrip('A')==p)].copy(); 
        if not len(d): print(p,'no data'); continue
        d['night']=np.floor(d.t-.2)
        try: T,e,ks,share,ki,N,P,n,nn=fit(d,q); nt+=[(p,)+x for x in N]
        except Exception as ex: print(p,'fail',repr(ex)[:150]); continue
        lo=hi=0; fk=0; w=0
        for k,name in enumerate(ks):
            c=name.split('|'); o=O[(O.planet==p)&(O.night==(-1 if c[1]=='survey' else int(c[0])))]
            o=o[o.inst==c[1]] if c[1]!='survey' else o; m=np.median(d.t.values[ki==k]); Dt=64.184+sum(m>x for x in (2453736.5,2454832.5,2456109.5,2457204.5,2457754.5))
            if len(o): v=float(o.offset.iloc[0]); lo+=share[k]*v; hi+=share[k]*v; fk+=share[k]; st=o.status.iloc[0]
            else: v=np.nan; hi+=share[k]*Dt; st='unknown'
            sh.append((p,name,nn[k],round(share[k],4),v,round(Dt,2),st))
        out.append(dict(planet=p,n=n,fit_minus_printed_T0=round(T,1),fit_err=round(e,1),printed_err=round(q.eT0*86400,1),share_known=round(fk,3),shift_if_unknown_TDB=round(lo,1),shift_if_unknown_UTC=round(hi,1))); print(out[-1],flush=True)
        pd.DataFrame(nt,columns='planet dataset epoch T_printed_clock err_s beta n n_before n_after'.split()).to_csv(a[4].replace('.csv','_times.csv'),index=False)
        pd.DataFrame(out).to_csv(a[3],index=False); pd.DataFrame(sh,columns='planet dataset n share offset_s tdb_minus_utc_s status'.split()).to_csv(a[4],index=False)
if __name__=='__main__':
    if len(sys.argv)<6: sys.exit(__doc__)
    main(sys.argv[1:])
