"""TIC 219605936: rebuilds the quoted cycles from the tables in this folder.
  uv run --with numpy python check_cycles.py                       size and timing of each cycle in every survey, frequency fits, alias test, the 4.84 h wave (seconds)
  uv run --with numpy,finufft python check_cycles.py search 25     blind search, 60 to 1000 cycles a day: each survey alone, then the second cycle in all together against 25 shuffled copies (10 to 40 minutes); writes search.csv, which the figure uses
'Strength' is the drop in chi-square when one sine wave is fitted. Phase is the time of maximum light, in cycles, counted from day 2000 of the tables' clock (barycentric)."""
import sys,glob,os,numpy as np
H=os.path.dirname(os.path.abspath(__file__)); L=lambda f,**k: np.genfromtxt(f'{H}/{f}',delimiter=',',names=True,dtype=None,encoding='utf8',**k)
F1,F2,FO=297.94757,264.63356,4.95432; T0=2000.
def ztf(b):
    d=L('ztf.csv'); d=d[d['band']==b]; t=d['bjd_tdb_minus_2457000']; q=d['ztf_object']*100+np.floor((t-1150)/365).astype(int); y=np.full(len(t),np.nan)
    for k in np.unique(q):   # each CCD quadrant and season gets its own zero point
        m=q==k
        if m.sum()>4: y[m]=-(d['mag'][m]-np.median(d['mag'][m]))*np.log(10)/2.5
    g=abs(y)<.055; s=y[g].std(); return t[g],y[g],np.hypot(d['mag_error'][g],.008),q[g]
def tess(s):
    r=[l.rstrip('\n').split(',') for p in (1,2) for l in open(f'{H}/tess_fast_{s}_{p}.csv')][:]; o=np.array([(float(z[0])+(i-1)*20/86400,float(z[1+i])/1e3) for z in r if z[0][0]!='b' for i in range(3) if z[1+i]]); return o[:,0],o[:,1],np.full(len(o),o[:,1].std()),np.full(len(o),s)
def gaia():
    d=L('gaia_g.csv'); y=d['g_flux']/np.median(d['g_flux'])-1; g=abs(y-np.median(y))<5*1.4826*np.median(abs(y-np.median(y))); return d['bjd_tdb_minus_2457000'][g],y[g],np.full(g.sum(),y[g].std()),np.zeros(g.sum())
def basis(t,fs): return np.column_stack([np.ones(len(t))]+[g(2*np.pi*f*(t-T0)) for f in fs for g in (np.cos,np.sin)])
def fit(d,fs):
    t,y,s=d[:3]; M=basis(t,fs)/s[:,None]; C=np.linalg.inv(M.T@M); p=C@(M.T@(y/s)); r=y-basis(t,fs)@p; c=((r/s)**2).sum()/(len(t)-len(p)); o=[]
    for i in range(len(fs)): a,b=p[1+2*i:3+2*i]; A=np.hypot(a,b); e=np.sqrt(C[1+2*i,1+2*i]*c); o.append((A,e,(np.arctan2(b,a)/2/np.pi)%1,e/A/2/np.pi))
    return o,r
def strength(D,f,base,ratio):   # one phase and fixed size ratios in all surveys
    X=np.zeros((2,2)); Y=np.zeros(2)
    for k,d in D.items(): M=basis(d[0],[f])[:,1:]*ratio[k]/d[2][:,None]; X+=M.T@M; Y+=M.T@(base[k]/d[2])
    p=np.linalg.solve(X,Y); return p@Y
def fitone(d,r,f):   # strength in one survey, own size and phase
    X=basis(d[0],[f])[:,1:]/d[2][:,None]; Y=X.T@(r/d[2]); return Y@np.linalg.solve(X.T@X,Y)
def refine(D,f,base,ratio,h=4e-4):
    g=np.linspace(f-h,f+h,161); c=np.array([strength(D,x,base,ratio) for x in g]); i=np.clip(c.argmax(),4,156); q=np.polyfit(g[i-4:i+5]-g[i],-c[i-4:i+5],2); return g[i]-q[1]/2/q[0],q[0]**-.5,c.max()
def ls(t,y,s,lo,df,n):   # least-squares strength on a frequency grid
    import finufft; w=1/s**2; y=y-np.average(y,weights=w); c=lo+df*(n//2); u=t-t.mean()
    nu=lambda v,m: finufft.nufft1d1(np.mod(2*np.pi*m*df*u+np.pi,2*np.pi)-np.pi,(v*np.exp(-2j*np.pi*m*c*u)).astype(complex),n,isign=-1,eps=1e-7)
    A,G=nu(w*y,1),nu(w,2); C,S=A.real,-A.imag; W=w.sum(); a,b,x=(W+G.real)/2,(W-G.real)/2,-G.imag/2; return lo+df*np.arange(n),(b*C*C+a*S*S-2*x*C*S)/(a*b-x*x)
def scan(t,y,s,df,keep=1,curve=None):
    o=[]; n=int(20/df)
    for lo in range(60,1000,20):
        f,p=ls(t,y,s,lo,df,n)
        if curve is not None: b=np.floor(f).astype(int); curve+=[(k,p[b==k].max()) for k in range(lo,lo+20)]
        for _ in range(keep): j=p.argmax(); o.append((p[j],f[j])); p[abs(f-f[j])<.004]=0
    return sorted(o,reverse=True)
D={'ZTF g':ztf('g'),'ZTF r':ztf('r'),'TESS 81':tess(81),'TESS 82':tess(82)}; RAT={'ZTF g':6.0,'ZTF r':4.2,'TESS 81':1.6,'TESS 82':1.6}
if __name__=='__main__' and sys.argv[1:2]!=['search']:
    print('survey     points   290.0 s: half size (0.1 per cent), phase      326.5 s: half size, phase')
    for k,d in {**D,'Gaia G':gaia()}.items():
        (a,b),_=fit(d,[F1,F2]); print(f'{k:9s} {len(d[0]):6d}   {1e3*a[0]:6.2f} +- {1e3*a[1]:.2f}   {a[2]:.3f} +- {a[3]:.3f}         {1e3*b[0]:6.2f} +- {1e3*b[1]:.2f}   {b[2]:.3f} +- {b[3]:.3f}')
    B={k:fit(d,[F2,FO])[1] for k,d in D.items()}; f,e,c=refine(D,F1,B,RAT); print(f'first cycle, ZTF and TESS together: {f:.6f} +- {e:.6f} a day = {86400/f:.5f} +- {86400*e/f**2:.5f} s, strength {c:.0f}')
    B={k:fit(d,[F1,FO])[1] for k,d in D.items()}; g,e,c=refine(D,F2,B,RAT); print(f'second cycle, together:             {g:.6f} +- {e:.6f} a day = {86400/g:.5f} +- {86400*e/g**2:.5f} s, strength {c:.0f}')
    for n,x in (('ZTF alone',('ZTF g','ZTF r')),('TESS alone',('TESS 81','TESS 82'))): print(f'   second cycle, {n}: strength '+', '.join(f'{strength({k:D[k] for k in x},q,B,RAT):.1f} at {q:.4f} a day' for q in (g,g-1.00274,g+1.0)))
    rng=np.random.default_rng(3); Z={k:D[k] for k in ('ZTF g','ZTF r')}; top=lambda x: max(sum(fitone(Z[k],B[k],v) for k in Z) for v in np.arange(x-.012,x+.012,5e-5))
    c=np.array([top(x) for x in rng.uniform(100,900,300)]); v=top(264.634); print(f'   place picked in TESS (264.634 a day), tested in ZTF: strength {v:.1f}; 300 random places reach {np.median(c):.1f} (median), {c.max():.1f} (highest)')
    print(f'difference of the two frequencies: {(f-g):.3f} a day = {(f-g)/FO:.3f} times the 4.84 h frequency; ratio {f/g:.4f}')
    print(f'alias test: the second frequency is {g/FO:.3f} times the 4.84 h frequency, its period {86400/g/20:.3f} times the 20 s step of TESS; a noise-free 4.84 h wave (with its first overtone, sizes as measured) read at the real times gives at the second frequency, against what is seen (half sizes, 0.1 per cent):')
    for k,x in D.items():
        w=fit(x,[f,g,FO,2*FO])[0]; m=sum(w[i][0]*np.cos(2*np.pi*(q*(x[0]-T0)-w[i][2])) for i,q in ((2,FO),(3,2*FO))); print(f'   {k}: {1e3*fit((x[0],m,x[2]),[g])[0][0][0]:.2f} against {1e3*w[1][0]:.2f} +- {1e3*w[1][1]:.2f}')
    d=L('tess_slow.csv'); t=d[d.dtype.names[1]]; y=d[d.dtype.names[2]]/1e3; S={s:(t[d['sector']==s],y[d['sector']==s],np.full((d['sector']==s).sum(),y[d['sector']==s].std())) for s in np.unique(d['sector'])}; S['ZTF r']=D['ZTF r'][:3]
    print('4.84 h wave: strongest frequency between 1.2 and 12 a day in each TESS sector alone, and size and phase at %.5f a day'%FO)
    for s,q in S.items():
        g=np.arange(1.2,12,.002 if s!='ZTF r' else 1); u=np.exp(-2j*np.pi*np.outer(g,q[0]-T0))@(q[1]-q[1].mean()); a=fit(q,[FO])[0][0]; print(f'   {s}: '+('' if s=='ZTF r' else f'{g[abs(u).argmax()]:.3f} a day;')+f' half size {1e3*a[0]:.2f} +- {1e3*a[1]:.2f}, phase {a[2]:.3f} +- {a[3]:.3f}')
    g=np.arange(4.93,4.98,1e-5); A=sum(np.exp(-2j*np.pi*np.outer(g,q[0]-T0))@((q[1]-q[1].mean())/q[2]**2) for q in S.values()); P=abs(A)**2/sum((((q[1]-q[1].mean())/q[2]**2)**2).sum() for q in S.values()); i=P.argmax(); print(f'   all together: {g[i]:.5f} a day = {24/g[i]:.4f} h (power {P[i]:.0f}; next best {max(P[abs(g-g[i])>1e-3]):.0f} at {g[np.where(abs(g-g[i])>1e-3,P,0).argmax()]:.5f})')
elif __name__=='__main__':
    N=int(sys.argv[2]) if len(sys.argv)>2 else 25; rng=np.random.default_rng(1); df=1/2763/6
    for k,d in D.items(): print(f'{k} alone, strongest: '+', '.join(f'{f:.4f} ({p:.0f})' for p,f in scan(*d[:3],df,2)[:4]),flush=True)
    def joint(first):   # residuals of all four surveys on one scale; the 4.84 h wave is always out of ZTF, the first cycle only if first is given
        X=[]
        for k,d in D.items(): fs=first+([FO] if k[0]=='Z' else []); r=fit(d,fs)[1] if fs else d[1]; X.append((d[0],r/RAT[k]*1e3,d[2]/RAT[k]*1e3,d[3]))
        return [np.concatenate(v) for v in zip(*X)]
    c0,c1=[],[]; scan(*joint([])[:3],df,1,c0); t,y,s,q=joint([F1]); o=scan(t,y,s,df,3,c1); print('first cycle and 4.84 h wave taken out, all together: '+', '.join(f'{f:.4f} ({p:.1f})' for p,f in o[:6]),flush=True)
    open(f'{H}/search.csv','w').write('cycles_per_day_from,strength_before,strength_after_first_cycle_removed\n'+''.join(f'{k},{a:.1f},{b:.1f}\n' for (k,a),(_,b) in zip(c0,c1)))
    G=[np.where(q==k)[0] for k in np.unique(q)]; m=[]
    for _ in range(N):
        z=y.copy()
        for g in G: z[g]=z[rng.permutation(g)]
        m.append(scan(t,z,s,df)[0][0])
    if N: print(f'highest in {N} shuffled copies: median {np.median(m):.1f}, maximum {max(m):.1f}')
