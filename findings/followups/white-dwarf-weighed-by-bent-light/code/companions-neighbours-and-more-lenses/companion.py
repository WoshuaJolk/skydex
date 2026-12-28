#!/usr/bin/env python3
"""Could an unseen companion of the background star do it? Simulates realistic companions and compares, on the 73 visits of visits.csv:
 (1) companion, no bent light   (2) bent light of 1.149 Suns, single star   (3) bent light of free mass plus a companion that may be there.
Then the places of the star in the VLT images of 2022 and the Webb images of 2024 are added (fors2.py, webb.py).
python3 companion.py [number of simulated companions, default 2,000,000]     needs numpy, astropy; about 3 minutes"""
import csv,os,sys
import numpy as np
HERE=os.path.dirname(os.path.abspath(__file__))
P=[p for p in (os.path.join(HERE,'visits.csv'),os.path.join(HERE,'../../../../code/white-dwarf-weighed-by-bent-light/visits.csv')) if os.path.exists(p)][0]
V=list(csv.DictReader(open(P))); col=lambda k:np.array([float(r[k]) for r in V])
t,psi,pf,pe,pn=col('year')-2017.5,np.radians(col('scan_angle_deg')),col('parallax_factor'),col('parallax_east'),col('parallax_north')
s,c=np.sin(psi),np.cos(psi)
DWARF=(132.5848360529244,-58.799493459154405,-418.6115,458.7913,42.8840); STAR=(132.5845314821561,-58.799706643008214,-5.7376,1.0556,0.4191); K=8.1440
E=(STAR[0]-DWARF[0])*3.6e6*np.cos(np.radians(STAR[1]))+(STAR[2]-DWARF[2])*t+(STAR[4]-DWARF[4])*pe; N=(STAR[1]-DWARF[1])*3.6e6+(STAR[3]-DWARF[3])*t+(STAR[4]-DWARF[4])*pn
bend=K*(DWARF[4]-STAR[4])*(E*s+N*c)/(E**2+N**2)          # one Sun
def orbits(n,rng,m1=.9,dist=2.2,edist=.15,fbin=.45,fdark=.15,mu=5.03,sd=2.28):
    """along-scan wobble (mas) of the light centre in every visit; n stars of which a share fbin has a companion. Returns only the double ones"""
    k=rng.random(n)<fbin; k=int(k.sum()); P=10**np.where(True,rng.normal(mu,sd,k),0)/365.25       # years
    q=rng.uniform(.1,1,k); light=q**4.5; dark=rng.random(k)<fdark; q=np.where(dark,.6/m1,q); light=np.where(dark,0,light)
    d=np.clip(rng.normal(dist,edist,k),1.5,3.5); a=(m1*(1+q)*P**2)**(1/3)/d*abs(q/(1+q)-light/(1+light))                        # AU / kpc = mas
    ok=(P>.02)&(a>.01)                                   # smaller wobbles cannot matter
    e=np.where(P<12/365.25,0,rng.uniform(0,.9,k)); M0=rng.uniform(0,2*np.pi,k); w=rng.uniform(0,2*np.pi,k); O=rng.uniform(0,2*np.pi,k); ci=rng.uniform(-1,1,k)
    return a,P,e,M0,w,O,ci,ok
def wobble(a,P,e,M0,w,O,ci):
    M=(2*np.pi*t[None]/P[:,None]+M0[:,None])%(2*np.pi); e=e[:,None]; x=M+e*np.sin(M)
    for _ in range(25): x=x-(x-e*np.sin(x)-M)/(1-e*np.cos(x))
    X,Y=np.cos(x)-e,np.sqrt(1-e*e)*np.sin(x); cw,sw,cO,sO=np.cos(w),np.sin(w),np.cos(O),np.sin(O)
    A,B,F,G=(q[:,None]*a[:,None] for q in (cw*cO-sw*sO*ci,cw*sO+sw*cO*ci,-sw*cO-cw*sO*ci,-sw*sO+cw*cO*ci))
    return (B*X+G*Y)*s+(A*X+F*Y)*c
def run(y,err,n,seed=1,quiet=False,mtrue=1.149,**kw):
    rng=np.random.default_rng(seed); Q=np.linalg.qr((np.array([s,c,s*t,c*t,pf])/err).T)[0]; pr=lambda v:v-(v@Q)@Q.T
    y0,g0=pr(y/err),pr(bend/err); chi=lambda r:(r**2).sum(-1); m=np.linspace(0,3,301); dm=m[1]-m[0]; fb=kw.get('fbin',.45)
    single=np.exp(-.5*(chi(y0[None]-m[:,None]*g0[None])-chi(y0-mtrue*g0))); ref=chi(y0-mtrue*g0); L1=L3=0.; L3m=np.zeros(len(m)); nb=0; keep=[]
    a,P,*r,ok=orbits(n,rng,**kw); idx=np.where(ok)[0]; ntot=len(a); small=ntot-len(idx); f0=0
    for i0 in range(0,len(idx),20000):
        j=idx[i0:i0+20000]; h=pr(wobble(a[j],P[j],*[q[j] for q in r])/err); r0=y0-h; c0=chi(r0); l=np.exp(-.5*(c0-ref)); L1+=l.sum()
        b,gg=r0@g0,g0@g0; lm=np.exp(-.5*(c0[:,None]-2*m*b[:,None]+m*m*gg-ref)); L3m+=lm.sum(0); k=np.where(l>.02)[0]; keep+=[(P[j[q]],a[j[q]],l[q]) for q in k]
    null=np.exp(-.5*(chi(y0)-ref)); L1=(1-fb)*null+fb*(L1+small*null)/ntot; post=(1-fb)*single+fb*(L3m+small*single)/ntot
    Zfree=post.sum()*dm/3; pm=post/post.sum(); mean=(pm*m).sum(); sdv=np.sqrt((pm*(m-mean)**2).sum()); cum=pm.cumsum(); q=[m[np.searchsorted(cum,v)] for v in (.025,.16,.5,.84,.975)]
    ps=single/single.sum(); ms=(ps*m).sum()
    if not quiet: print(f'companions simulated {ntot}; chi2: straight path {chi(y0):.1f}, bending by {mtrue} Suns {ref:.1f}')
    return dict(R=1/L1,Rcomp=1/max((L1-(1-fb)*null)/fb,1e-300),mass=mean,err=sdv,q=q,single=(ms,np.sqrt((ps*(m-ms)**2).sum())),keep=keep,Z3=Zfree,post=pm,m=m,post1=ps)
def with_images(y,err,n):
    """the same odds with the star's places of 2022 (4.6 mas) and 2024 (3.2 mas) added; offsets are measured minus the Gaia DR4 path"""
    global t,s,c,pf,bend
    from astropy.coordinates import get_body_barycentric; from astropy.time import Time
    a,d=np.radians(STAR[:2]); o=(t,s,c,pf,bend); q=[list(v) for v in (*o,y,err)]
    for Y,(e_,n_),sg in ((2022.9636,(-1.8,3.4),4.6),(2024.1735,(7.5,2.9),3.2)):
        g=get_body_barycentric('earth',Time(Y,format='jyear')).xyz.to('au').value; x=g[0]*np.sin(a)-g[1]*np.cos(a); z=g[0]*np.cos(a)*np.sin(d)+g[1]*np.sin(a)*np.sin(d)-g[2]*np.cos(d); u=Y-2017.5
        E=(STAR[0]-DWARF[0])*3.6e6*np.cos(d)+(STAR[2]-DWARF[2])*u+(STAR[4]-DWARF[4])*x; N=(STAR[1]-DWARF[1])*3.6e6+(STAR[3]-DWARF[3])*u+(STAR[4]-DWARF[4])*z; th=K*(DWARF[4]-STAR[4])/(E**2+N**2)
        for r in ((u,1,0,x,th*E,STAR[2]*u+STAR[4]*x+e_,sg),(u,0,1,z,th*N,STAR[3]*u+STAR[4]*z+n_,sg)): [l.append(v) for l,v in zip(q,r)]
    q=[np.array(l,float) for l in q]; t,s,c,pf,bend=q[:5]; r=run(q[5],q[6],n); t,s,c,pf,bend=o; return r
if __name__=='__main__':
    n=int(sys.argv[1]) if len(sys.argv)>1 else 2000000; y,err=col('position_corrected_mas'),col('error_mas')
    for nm,sc,kw in (('realistic companions',1,{}),('errors 30 per cent larger',1.3,{}),('every star double',1,dict(fbin=1.)),('periods 1 to 30 years only, every star double',1,dict(fbin=1.,mu=3.35,sd=.5)),('star 1.8 kpc away',1,dict(dist=1.8,edist=.05))):
        o=run(y,err*sc,n if nm[0]=='r' else n//3,**kw); print(f"{nm:48s} bent light favoured over 'companion or nothing' {o['R']:.0f} to 1, over a companion alone {o['Rcomp']:.0f} to 1; mass with companions allowed {o['mass']:.2f} +- {o['err']:.2f} (95%: {o['q'][0]:.2f} to {o['q'][4]:.2f}); without {o['single'][0]:.2f} +- {o['single'][1]:.2f}")
        if nm[0]=='r' and o['keep']: k=np.array(o['keep']); print('   companions that fit nearly as well: median period %.1f yr, wobble %.2f mas'%(np.median(k[:,0]),np.median(k[:,1])),len(k),'of',n)

    o=with_images(y,err,n//3); print(f"with the VLT and Webb places added: {o['R']:.0f} to 1 over 'companion or nothing', {o['Rcomp']:.0f} to 1 over a companion alone; mass {o['mass']:.2f} +- {o['err']:.2f}")
