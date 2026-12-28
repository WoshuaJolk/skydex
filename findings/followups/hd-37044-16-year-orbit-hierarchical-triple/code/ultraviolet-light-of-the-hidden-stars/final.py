"""Final numbers: pulsating control giants only. Light share asked for by the ultraviolet excess, and tests of the method."""
import io,contextlib,numpy as np
with contextlib.redirect_stdout(io.StringIO()): exec(open('seis.py').read())
rng=np.random.default_rng(7);obs=S['N'][0]
cols=[c,m,lambda q:q['ebv']-.03,n1];X=lambda q:np.array([np.ones_like(q['c'])]+[f(q) for f in cols]).T
p0,r0,s0,k0=robust(X(Q),Q['N']-Q['G']);v0=(S['N']-S['G']-X(S)@p0)[0]
print(f"pulsating giants {len(r0)}, scatter {s0:.3f}, excess {-v0:.3f} mag, as bright {np.sum(r0<=v0)}; colour slope {p0[1]:.1f}, metal slope {p0[2]:.2f}")
print('metallicity needed for no excess: %.2f'%(.1+v0/p0[2]))
def gi(cg,mh):return p0@np.array([1,cg-c0,mh-.1,S['ebv'][0]-.03,0.])
grid=np.r_[1e-6,np.arange(.0025,.2,.0025)]
def curve(n,mh=.1):
    a=[pred(f,n,mh) for f in grid];cg=np.array([np.ravel(q[3])[0] for q in a]);Md=np.array([np.ravel(q[4])[0] for q in a]);nd=np.array([np.ravel(q[2])[0] for q in a])
    return np.array([G0-2.5*np.log10(1-f)+gi(x,mh) for f,x in zip(grid,cg)]),nd,Md
tot=lambda g,d:-2.5*np.log10(10**(-.4*g)+10**(-.4*d))
for n in(1,2,3):
    ng,nd,Md=curve(n);out=[]
    for _ in range(8000):
        dm=rng.normal(0,.1);t=tot(ng+p0[2]*dm+r0[rng.integers(len(r0))],nd+pd[3]*dm+rng.normal(0,sd));w=np.where(t<obs)[0]
        out.append(grid[w[0]] if len(w) else np.nan)
    q=np.nanpercentile(out,[2.5,16,50,84,97.5]);print(f"{n} dwarf(s): share {100*q[2]:.1f}% (68%: {100*q[1]:.1f}-{100*q[3]:.1f}; 95%: {100*q[0]:.1f}-{100*q[4]:.1f}), M_G each {np.interp(q[2],grid,Md):.2f}")
    for f in(.038,.047):
        i=np.argmin(abs(grid-f));print(f"     at {100*f:.1f}%: predicted NUV {tot(np.interp(f,grid,ng),np.interp(f,grid,nd)):.2f}")
# injection
ng,nd,_=curve(2)
for ft in(0,.03,.05,.08):
    v=[]
    for a in r0[k0]:
        t=tot(np.interp(ft,grid,ng)+a,np.interp(ft,grid,nd)+rng.normal(0,sd));w=np.where(tot(ng,nd)<t)[0];v.append(grid[w[0]] if len(w) else np.nan)
    print('injected pair %d%% -> %.1f%% (68%%: %.1f-%.1f)'%(100*ft,*100*np.nanpercentile(v,[50,16,84])))
# a white dwarf alone: far-ultraviolet not detected in 158 s (about 20 mag)
h,cc,kB=6.626e-27,2.998e10,1.381e-16
def bb(T,R,lam):
    nu=cc/(lam*1e-8);f=np.pi*2*h*nu**3/cc**2/(np.exp(h*nu/kB/T)-1)*(R*6.957e10/(470*3.086e18))**2;return -2.5*np.log10(f)-48.6
for T in(12000,15000,20000,30000):print('white dwarf 1.0 Msun (0.008 Rsun)',T,'FUV %.1f NUV %.1f'%(bb(T,.008,1535),bb(T,.008,2300)))
