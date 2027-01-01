"""Eclipse centres of Vela X-1 from RXTE/ASM (5 to 12 keV, 1996 to 2011) and Swift/BAT (15 to 50 keV, 2005 to 2026), with one
method that is independent of measure_bat.py. Writes asm_bat_eclipses.csv. Use: python measure_asm.py <raw folder> <output folder>
Raw files: xa_velax1_d1.col from heasarc.gsfc.nasa.gov (ASM products) and VelaX-1.orbit.lc.txt (see measure_bat.py)."""
import sys
from pathlib import Path
import numpy as np
RAW=Path(sys.argv[1])
from astropy.io import fits
rng=np.random.default_rng(11)
P,T0=8.9643,55000.; yr=lambda t:2000+(t-51544.5)/365.25
def bary(t):  # approx Sun-Earth light time toward the source, days, added to TT
    n=t-51544.5; g=np.radians(357.528+.9856003*n); L=np.radians(280.46+.9856474*n+1.915*np.sin(g)+.02*np.sin(2*g)); R=1.00014-.01671*np.cos(g)
    ep=np.radians(23.439); s=np.array([np.cos(L),np.cos(ep)*np.sin(L),np.sin(ep)*np.sin(L)])*R; a,d=np.radians([135.5286,-40.5547]); u=np.array([np.cos(d)*np.cos(a),np.cos(d)*np.sin(a),np.sin(d)])
    return -(u@s)*499.005/86400
def bat():
    T=[]
    for l in open(RAW/'VelaX-1.orbit.lc.txt'):
        if l[0]=='#': continue
        f=l.split()
        if f[10]!='0' or float(f[2])<1e-3 or float(f[2])>.03: continue
        T.append((51910+float(f[0])/86400+32/86400,float(f[1]),float(f[2])))
    return np.array(T).T
def asm():
    d=fits.open(RAW/'xa_velax1_d1.col')[1].data; d=d[np.char.strip(np.array(d['BAND']).astype(str))=='C']; m=d['RDCHI_SQ']<1.5
    return 49353+np.array(d['TIME'],float)[m],np.array(d['RATE'],float)[m],np.array(d['ERROR'],float)[m]
def phase(t,sh=0,Pd=0):
    t=t+bary(t); n=np.round((t-T0)/P); return t-T0-n*P,n
GR=np.arange(-2,2.001,.05); C=(GR[1:]+GR[:-1])/2
def prof(x,r,how):
    k=np.digitize(x,GR)-1; o=np.full(len(C),np.nan); e=o.copy()
    for i in range(len(C)):
        v=r[k==i]
        if len(v)>=6:
            o[i]=np.median(v) if how=='med' else v.mean(); e[i]=1.25*v.std()/len(v)**.5
    return o,e
def trap(x,p):  # common width shape, separate ramps
    c,hi,he,wi,we=p; return np.maximum(np.clip((-(x-c)-hi)/wi+.5,0,1),np.clip(((x-c)-he)/we+.5,0,1))
from scipy.optimize import least_squares
def shape(o,e):
    m=np.isfinite(o)&(e>0)
    f=lambda q:((q[5]+(q[6]+q[7]*C+q[8]*C*C)*trap(C,(q[0],q[1],q[1],abs(q[3])+.02,abs(q[4])+.02))-o)/e)[m]
    s=max(np.nanpercentile(o,80),1e-3); best=None
    for c0 in(-.1,.1,.3):
        q=least_squares(f,[c0,.9,0,.2,.2,0,s,0,0],x_scale=[.1,.1,1,.1,.1,s*.1,s,s*.3,s*.3],loss='soft_l1');best=q if best is None or q.cost<best.cost else best
    return best.x
def centre(o,e,sh):  # only centre and baseline free
    m=np.isfinite(o)&(e>0);b=(9e99,0);cs=np.arange(-.5,.9,.005);V=[]
    for c in cs:
        t=trap(C,(c,sh[1],sh[1],abs(sh[3])+.02,abs(sh[4])+.02));A=np.c_[np.ones(len(C)),t,t*C,t*C*C][m]/e[m][:,None];y=o[m]/e[m];z=np.linalg.lstsq(A,y,rcond=None)[0];V.append(((A@z-y)**2).sum())
    V=np.array(V);i=V.argmin()
    if 0<i<len(V)-1:
        d=V[i-1]-2*V[i]+V[i+1];return cs[i]+.005*.5*(V[i-1]-V[i+1])/d
    return cs[i]
def era(data,ed,how='med',cut=None,nb=60,glob=None):
    t,r,er=data
    if cut: r=np.minimum(r,cut)
    x,n=phase(t); w=np.abs(x)<2
    x,n,r,t=x[w],n[w],r[w],t[w]
    sh=glob if glob is not None else shape(*prof(x+5.5e-3*0,r,how)); out=[]
    for a,b in zip(ed[:-1],ed[1:]):
        m=(yr(t)>=a)&(yr(t)<b); X,N,R=x[m],n[m],r[m]; u=np.unique(N)
        if len(u)<15: continue
        c=centre(*prof(X,R,how),sh); ix=[np.where(N==q)[0] for q in u]; B=[]
        for _ in range(nb):
            j=np.concatenate([ix[q] for q in rng.integers(0,len(u),len(u))]);B.append(centre(*prof(X[j],R[j],how),sh))
        B=np.array(B); s=max(1.4826*np.median(abs(B-np.median(B))),min(B.std(),.05)); k=round(N.mean()); out.append((k,c,s,len(u)))
    return sh,out
if __name__=='__main__':
    L=['set,years,orbits,mid_eclipse_mjd,err_d']
    for nm,d,ed in(('ASM',asm(),[1996,1998,2000,2002,2004,2006,2008,2010,2012]),('BAT',bat(),[2005,2007,2009,2011,2013,2015,2017,2019,2021,2023,2024,2027])):
        for k,c,e,n in era(d,ed)[1]: L.append('%s,%.1f,%d,%.4f,%.4f'%(nm,yr(T0+k*P),n,T0+k*P+c,e))
    open(Path(sys.argv[2])/'asm_bat_eclipses.csv','w',newline='\n').write('\n'.join(L)+'\n')
