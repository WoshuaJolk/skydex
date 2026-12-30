"""HD 259440: orbit of the Be star in the raw Gaia passes, shape and time from the published speeds. Own code.
Free: position, motion, parallax (5), size a, tilt, node, extra noise (maximum likelihood)."""
import csv,numpy as np
from orbit import reduce_epochs,kepler
csv.field_size_limit(10**9);I='3131822364779745536';ZP=-.0613;J=2457936.875;KM=29.7847
SOL={'SALT+C12':(317.3,.40,2454989.8,247.3,6.9,.8),'SALT+M18':(317.3,.75,2455042.2,274.0,7.3,3.9),'C12':(317.3,.83,2455488.8,128.5,22.1,5.8),'M18':(317.3,.76,2454405.4,255.5,7.5,4.9)}
def agis(rows):    # all CCD positions that Gaia's own solution used, one mean per passage
    o=[]
    for r in rows:
        if r['blended']=='true' or r['multipeak']=='true':continue
        u=np.array([x.strip()=='true' for x in r['used_by_agis_al'].strip('() ').split(',')]);g=lambda k:np.array([float(x) if x.strip() not in('','null','NaN','nan') else np.nan for x in r[k].strip('() ').split(',')]);y,s,t,p=[g(k) for k in('centroid_pos_al','centroid_pos_error_al','obs_time_tcb','scan_pos_angle')];u=u&np.isfinite(y)&np.isfinite(s)&(s>0)
        if u.sum()<4:continue
        w=1/s[u]**2;m=(w*y[u]).sum()/w.sum();x=max(1.,np.sqrt((w*(y[u]-m)**2).sum()/(u.sum()-1)));p=np.radians(p[u]);o.append(((2010+((w*t[u]).sum()/w.sum()+float(r['obs_time_bary_corr']))/86400e9/365.25)-2017.5,m,x*w.sum()**-.5,np.arctan2(np.sin(p).mean(),np.cos(p).mean()),float(r['parallax_factor_al'])))
    return dict(zip('t y s psi f'.split(),np.array(sorted(o)).T)) if len(o)>20 else None
def ld(i,own=False):   # own=True: our usual stricter choice of CCDs
    R=list(csv.DictReader(open(f'ea/{i}.csv')));d=reduce_epochs(R) if own else agis(R)
    if d is None or len(d['y'])<45:return None
    for _ in range(4):
        A=B5(d);w=1/np.hypot(d['s'],.03);r=d['y']-A@np.linalg.lstsq(A*w[:,None],d['y']*w,rcond=None)[0];k=abs(r)<5*np.hypot(d['s'],1.48*np.median(abs(r)))
        for n in('t','psi','y','s','f'):d[n]=d[n][k]
    return d
def B5(d):S,C=np.sin(d['psi']),np.cos(d['psi']);return np.array([S,C,S*d['t'],C*d['t'],d['f']]).T
CI=np.linspace(-1,1,41);OM=np.linspace(0,2*np.pi,72,endpoint=False);JT=np.r_[0,np.geomspace(.008,.5,26)]
def combos(w):     # Thiele-Innes B G A F (east X, east Y, north X, north Y) of a unit orbit for all tilts and nodes
    c,s=np.cos(w),np.sin(w);C,Z=np.cos(OM)[None],np.sin(OM)[None];i=CI[:,None];return np.stack([c*Z+s*C*i,-s*Z+c*C*i,c*C-s*Z*i,-s*C-c*Z*i],-1)     # tilt x node x 4
def cols(d,P,e,T):
    E=kepler(2*np.pi*((d['t']-(T-J)/365.25)*365.25/P%1),e);X,Y=np.cos(E)-e,np.sqrt(1-e*e)*np.sin(E);S,C=np.sin(d['psi']),np.cos(d['psi']);return np.array([S*X,S*Y,C*X,C*Y]).T
def like(d,O,V=None,y=None):   # best -2lnL without orbit, and with orbit; V: unit orbits (None: free Thiele-Innes)
    y=d['y'] if y is None else y;A=B5(d);b0=np.inf;b1=(np.inf,);
    for j in JT:
        v=d['s']**2+j*j;w=v**-.5;Q=np.linalg.qr(A*w[:,None])[0];r=y*w;r=r-Q@(Q.T@r);M=O*w[:,None];M=M-Q@(Q.T@M);L=np.log(v).sum();c0=r@r+L;b0=min(b0,c0);g=M.T@r;H=M.T@M
        if V is None:c=c0-g@np.linalg.solve(H+1e-9*np.eye(4),g);b1=min(b1,(c,j))
        else:
            n=V@g;h=np.einsum('...i,ij,...j',V,H,V);a=np.clip(n/h,0,None);c=c0-2*a*n+a*a*h;k=np.unravel_index(c.argmin(),c.shape)
            if c[k]<b1[0]:b1=(c[k],j,a[k],CI[k[0]],OM[k[1]],h[k]**-.5)
    return b0,b1
def prof(d,O,V,sz,y=None):   # -2lnL for a given size (array over tilt) minimised over node and noise; returns tilt array
    y=d['y'] if y is None else y;A=B5(d);b=np.full((len(sz),len(CI)),np.inf)
    for j in JT:
        v=d['s']**2+j*j;w=v**-.5;Q=np.linalg.qr(A*w[:,None])[0];r=y*w;r=r-Q@(Q.T@r);M=O*w[:,None];M=M-Q@(Q.T@M);c0=r@r+np.log(v).sum();n=V@(M.T@r);h=np.einsum('...i,ij,...j',V,M.T@M,V)
        for k,a in enumerate(sz):b[k]=np.minimum(b[k],(c0-2*a*n+a*a*h).min(1))
    return b
def size(M2,M1,P):return M2/(M1+M2)*((M1+M2)*(P/365.25)**2)**(1/3)     # star's own orbit, au
PG=1/np.linspace(1/2500,1/40,900)
def scan(a):       # best gain at each period of PG for eccentricity e
    i,e,own=a;d=ld(i,own);b0=like(d,cols(d,300,0.,J))[0];ph=[0.] if e==0 else np.arange(0,1,.1);return np.array([max(b0-like(d,cols(d,P,e,J+x*P))[1][0] for x in ph) for P in PG])
def main(own):
    d=ld(I,own);o=['## '+('stricter CCD choice' if own else 'CCDs of Gaia solution')+' passes %d median error %.3f mas'%(len(d['y']),np.median(d['s']))];q=.4216-ZP;M=np.array([.5,1,1.4,2,2.5,3,4,5,7,10])
    for n,(P,e,T,w,K,sK) in SOL.items():
        O=cols(d,P,e,T);V=combos(np.radians(w));b0,b=like(d,O,V);f=like(d,O)[1];o.append('%-9s gain %.1f (free shape of the ellipse %.1f), size %.0f +- %.0f uas, tilt %.0f, noise %.0f uas'%(n,b0-b[0],b0-f[0],b[2]*1e3,b[5]*1e3,np.degrees(np.arccos(b[3])),b[1]*1e3))
        for m1 in(13,16,19,25):
            sz=np.array([size(m,m1,P)*q for m in M]);p=prof(d,O,V,sz);Kp=np.array([s/q*np.sqrt(1-CI**2)/(P/365.25)/np.sqrt(1-e*e)*KM for s in sz]);pk=(p+((Kp-K)/sK)**2);o.append('   Be %d: '%m1+' '.join('%g: %.0f uas %.1f/%.1f |'%(m,s*1e3,x,y) for m,s,x,y in zip(M,sz,p.min(1)-b[0],pk.min(1)-pk.min())))
    return '\n'.join(o)
if __name__=='__main__':
    from multiprocessing import Pool
    with Pool(8) as p:
        A=p.map_async(main,(False,True),chunksize=1);G=p.map(scan,[(I,e,o) for o in(False,True) for e in(.75,.4,0.)],chunksize=1);print('gain without K / with K, 0 = best\n'+'\n'.join(A.get()))
    for (o,e),g in zip([(o,e) for o in(False,True) for e in(.75,.4,0.)],G):
        k=np.argsort(-g)[:500];z=[];[z.append(i) for i in k if all(abs(i-j)>6 for j in z)];c=g[abs(PG-317.3)<9].max();print('blind %s e=%.2f best periods'%('strict' if o else 'Gaia  ',e),' '.join('%.0f:%.1f'%(PG[i],g[i]) for i in z[:7]),'| near 317 d %.1f; periods with more: %.1f%%'%(c,100*np.mean(g>c)))
