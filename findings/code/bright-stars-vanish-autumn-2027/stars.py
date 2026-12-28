"""Bright star positions.

UBSC entries made with the Flagstaff telescope (source flag 1 or 3) match Gaia to 1 to 2 mas and are used as they are.
Entries that rest on the URAT telescope (flag 2) are off by about 15 mas, so for the 41 stars in the final list
star_choice.csv replaces them: Gaia where it is usable, else Hipparcos-2."""
import os, numpy as np, pandas as pd
MAS=np.radians(1/3.6e6); T91=2448349.0625          # one milliarcsecond in radians; catalogue epoch 1991.25
def tsv(f):
    L=[l.rstrip('\n').split('\t') for l in open(f) if l[:1]!='#' and l.strip()]; h=[x.strip() for x in L[0]]
    return pd.DataFrame([[float(x) if x.strip() else np.nan for x in l] for l in L[3:]],columns=h)
def hipparcos(r): return dict(src='Hipparcos-2',hp=r.Hpmag,ra=r.RArad,de=r.DErad,plx=r.Plx,pa=r.pmRA,pd=r.pmDE,t0=T91,c=np.diag([r.e_RArad,r.e_DErad,r.e_pmRA,r.e_pmDE])**2)
def load(maxhp=4.6):
    R={int(r.HIP):hipparcos(r) for r in tsv('hip2.tsv').itertuples()}
    for r in tsv('ubsc.tsv').itertuples():
        if r.Hpmag>=4.7: continue
        c=np.array([[r.e_RA_ICRS**2,r.c12,r.c14,r.c15],[r.c12,r.e_DE_ICRS**2,r.c24,r.c25],[r.c14,r.c24,r.e_pmRA**2,r.c45],[r.c15,r.c25,r.c45,r.e_pmDE**2]])
        R[int(r.HIP)]=dict(src='UBSC',hp=r.Hpmag,ra=r.RA_ICRS,de=r.DE_ICRS,plx=r.plx,pa=r.pmRA,pd=r.pmDE,t0=T91,c=c)
    Z=pd.read_csv(os.path.join(os.path.dirname(os.path.abspath(__file__)),'star_choice.csv')); H=tsv('hip2.tsv').set_index('HIP')
    for z in Z.itertuples():
        h=H.loc[z.hip]
        if z.use=='Hipparcos-2': R[z.hip]=hipparcos(h)
        if z.use=='double': R[z.hip]['src']='UBSC, double star'
        if z.use!='Gaia': continue
        T=T91+(z.epoch-1991.25)*365.25; y=z.epoch-1991.25; c=np.cos(np.radians(z.dec)); e1,e2=z.e_ra_mas,z.e_dec_mas
        if z.pm_ra==z.pm_ra: pa,pd_=z.pm_ra,z.pm_dec; C=np.diag([e1,e2,z.e_pm_ra,z.e_pm_dec])**2                 # Gaia's own motion
        else:                                                                                                   # motion from Hipparcos (1991) to Gaia
            pa,pd_=(z.ra-h.RArad)*3.6e6*c/y,(z.dec-h.DErad)*3.6e6/y; C=np.diag([e1**2,e2**2,(e1**2+h.e_RArad**2)/y**2,(e2**2+h.e_DErad**2)/y**2]); C[0,2]=C[2,0]=e1**2/y; C[1,3]=C[3,1]=e2**2/y
        R[z.hip].update(src=z.source,ra=z.ra,de=z.dec,pa=pa,pd=pd_,t0=T,c=C)
    d=pd.DataFrame([dict(hip=k,**v) for k,v in R.items()]); d=d[d.hp<maxhp].sort_values('hp').reset_index(drop=True); d['plx']=d.plx.clip(lower=0).fillna(0); return d
def arrays(d):
    """unit vector at J1991.25, change per day, parallax in rad (straight-line motion)"""
    f=lambda k:d[k].values.astype(float); a,b=np.radians(f('ra')),np.radians(f('de')); ca,sa,cb,sb=np.cos(a),np.sin(a),np.cos(b),np.sin(b)
    u=np.array([ca*cb,sa*cb,sb]).T; ea=np.array([-sa,ca,0*sa]).T; ed=np.array([-ca*sb,-sa*sb,cb]).T
    pm=(ea*f('pa')[:,None]+ed*f('pd')[:,None])*MAS/365.25
    return np.ascontiguousarray(np.c_[u+pm*(T91-f('t0'))[:,None],pm,f('plx')*MAS])
def cov(r,t):
    """2x2 error matrix (east, north), mas^2, at time t"""
    y=(t-r.t0)/365.25; J=np.array([[1,0,y,0],[0,1,0,y]]); return J@r.c@J.T
