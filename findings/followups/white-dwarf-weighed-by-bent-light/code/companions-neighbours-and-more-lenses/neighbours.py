#!/usr/bin/env python3
"""Can a star with no white dwarf in front of it fake the signal? And do pointing errors of the satellite matter?
Neighbours of the background star, seen by Gaia in the same years with nearly the same scan pattern, are fitted with the path of PM J08503-5848,
as if it passed in front of them at the same distance: the real path and 72 paths that are turned, mirrored or shifted by a year.
Then the mean leftover of the neighbours in each satellite passage is taken off the target, and its mass is fitted again.

python3 neighbours.py [number of stars, default all 414 of neighbours.csv]      about 25 minutes of downloads and 2 minutes of fits
Needs numpy, astropy, requests. Gaia files are kept in ./gaia_cache. Prints the numbers and writes neighbours_new.csv."""
import csv,sys,os,time
import numpy as np,requests
from concurrent.futures import ThreadPoolExecutor
from astropy.coordinates import get_body_barycentric
from astropy.time import Time
HERE=os.path.dirname(os.path.abspath(__file__)); PARENT=os.path.join(HERE,'../../../../code/white-dwarf-weighed-by-bent-light/')
CACHE='gaia_cache/'
def fetch(star,product='EPOCH_ASTROMETRY'):
    f=f'{CACHE}{star}_{product}.csv'
    for k in range(6):
        if os.path.exists(f) and os.path.getsize(f)>200: return f
        try:
            r=requests.get('https://gea.esac.esa.int/data-server/data',params=dict(ID=f'Gaia DR4 {star}',RETRIEVAL_TYPE=product,FORMAT='csv',DATA_STRUCTURE='DATAMODEL_GAIA',RELEASE='Gaia DR4'),timeout=200)
            if r.status_code==200 and r.text.startswith('solution_id'): open(f+'.part','w').write(r.text); os.replace(f+'.part',f); continue
        except requests.RequestException: pass
        time.sleep(3+4*k)
csv.field_size_limit(10**9)
K=8.1440; DWARF=(132.5848360529244,-58.799493459154405,-418.6115,458.7913,42.8840); STAR=(132.5845314821561,-58.799706643008214,-5.7376,1.0556,0.4191)
num=lambda t:np.array([float(q) if q.strip() not in('','NaN','null') else np.nan for q in t.strip().strip('()').split(',')]) if t.strip() else np.array([])
rev=lambda tid:204800*((tid>>17)&0x3FFFFFFFFFF)/21600e9
def visits(path):
    """per satellite passage: time (yr from 2017.5), scan angle, parallax factor, along-scan position and error (mas); AF2-AF9, as in weigh.py"""
    out=[]
    for r in csv.DictReader(open(path)):
        if '' in (r['obs_time_bary_corr'],r['centroid_pos_al'],r['parallax_factor_al']): continue
        tid=int(r['transit_id'])
        if rev(tid)<1317: continue
        t,w,e,p=(num(r[c])[1:9] for c in ('obs_time_tcb','centroid_pos_al','centroid_pos_error_al','scan_pos_angle')); k=np.isfinite(w)&np.isfinite(e)
        if k.sum()<3: continue
        t,w,e,p=t[k],w[k],np.maximum(e[k],1e-3),np.radians(p[k]); m=abs(w-np.median(w))<5*np.maximum(1.4826*np.median(abs(w-np.median(w))),e)
        if m.sum()<3: continue
        W=1/e[m]**2; c=np.average(w[m],weights=W); err=max(np.sqrt(max(((w[m]-c)**2*W).sum()/(m.sum()-1),1)/W.sum()),.02)
        out.append((tid,(t.mean()+float(r['obs_time_bary_corr']))/1e9/86400/365.25-7.5,np.arctan2(np.sin(p).mean(),np.cos(p).mean()),float(r['parallax_factor_al']),c,err,r['multipeak']=='true'))
    return np.array(out,dtype=[('tid','i8'),('t','f8'),('psi','f8'),('pf','f8'),('w','f8'),('e','f8'),('mp','?')])
_T=np.arange(-6,6,.01); _e=get_body_barycentric('earth',Time(2017.5+_T,format='jyear',scale='tcb')).xyz.to('au').value*1.01-.01*get_body_barycentric('sun',Time(2017.5+_T,format='jyear',scale='tcb')).xyz.to('au').value
_a,_d=np.radians(STAR[:2]); _pe=_e[0]*np.sin(_a)-_e[1]*np.cos(_a); _pn=_e[0]*np.cos(_a)*np.sin(_d)+_e[1]*np.sin(_a)*np.sin(_d)-_e[2]*np.cos(_d)
def bend(t,psi,angle=0.,mirror=1,dt=0.):
    """shift along the scan per Sun; path turned by angle, mirrored, or moved in time"""
    u=t+dt; pe,pn=np.interp(u,_T,_pe),np.interp(u,_T,_pn)
    E=(STAR[0]-DWARF[0])*3.6e6*np.cos(_d)+(STAR[2]-DWARF[2])*u+(STAR[4]-DWARF[4])*pe; N=(STAR[1]-DWARF[1])*3.6e6+(STAR[3]-DWARF[3])*u+(STAR[4]-DWARF[4])*pn
    E,N=mirror*E*np.cos(angle)-N*np.sin(angle),mirror*E*np.sin(angle)+N*np.cos(angle); return K*(DWARF[4]-STAR[4])*(E*np.sin(psi)+N*np.cos(psi))/(E**2+N**2)
def path(v): s,c=np.sin(v['psi']),np.cos(v['psi']); return np.array([s,c,s*v['t'],c*v['t'],v['pf']]).T
def clean(v,extra=None):
    """outliers beyond 4.5 sigma dropped one at a time, noise added until chi2/dof = 1 (five-number path, plus the mass when given)"""
    use=np.ones(len(v),bool); A=path(v) if extra is None else np.c_[path(v),extra]
    while True:
        lo,hi,x=0.,20.,0.
        for i in range(40):
            E=np.hypot(v['e'],x); B=A[use]/E[use,None]; p=np.linalg.lstsq(B,(v['w']/E)[use],rcond=None)[0]; r=(v['w']-A@p)/E; big=(r[use]**2).sum()>use.sum()-A.shape[1]
            if i==0 and not big: break
            lo,hi=(x,hi) if (big and i) or i==0 else (lo,x); x=(lo+hi)/2
        z=abs(r)*use
        if z.max()<4.5 or use.sum()<A.shape[1]+8: return use,x,p,np.linalg.inv(B.T@B),r
        use[z.argmax()]=False
def weigh(v,**k):
    b=bend(v['t'],v['psi'],**k); use,x,p,C,r=clean(v,b); return p[5],np.sqrt(C[5,5]),x,use
def table(ids,F):
    S=[]
    for i in ids:
        f=f'{F}{i}_EPOCH_ASTROMETRY.csv'
        if not os.path.exists(f): continue
        v=visits(f)
        if len(v)<45: continue
        use,x,p,C,r=clean(v)
        if x>.35 or use.mean()<.85: continue        # doubles and disturbed stars are no reference
        res=v['w']-path(v)@p; S.append((i,v,np.where(use,res,np.nan),np.hypot(v['e'],x)))
    return S
def common(S,times,skip=None):
    """weighted mean leftover of the other stars at each passage (within 2 minutes), its error and the number of stars"""
    t=np.concatenate([s[1]['t'] for s in S if s[0]!=skip]); r=np.concatenate([s[2] for s in S if s[0]!=skip]); e=np.concatenate([s[3] for s in S if s[0]!=skip]); k=np.isfinite(r); t,r,e=t[k],r[k],e[k]; o=np.argsort(t); t,r,e=t[o],r[o],e[o]
    out=[]
    for q in times:
        a,b=np.searchsorted(t,[q-4e-6,q+4e-6]); 
        if b-a<5: out.append((0.,0.,b-a)); continue
        x,W=r[a:b],1/e[a:b]**2; m=np.median(x); g=abs(x-m)<4*np.maximum(e[a:b],1.4826*np.median(abs(x-m))); out.append(((x[g]*W[g]).sum()/W[g].sum(),W[g].sum()**-.5,g.sum()))
    return np.array(out)
if __name__=='__main__':
    os.makedirs(CACHE,exist_ok=True); ids=[r['gaia_dr4'] for r in csv.DictReader(open(HERE+'/neighbours.csv'))]; ids=ids[:int(sys.argv[1])] if len(sys.argv)>1 else ids
    with ThreadPoolExecutor(8) as p: list(p.map(fetch,ids))
    T=[]; Z=[]; tracks=[(a,m,dt) for a in np.radians(np.arange(0,360,30)) for m in (1,-1) for dt in (-1,0,1)]
    for i in ids:
        f=f'{CACHE}{i}_EPOCH_ASTROMETRY.csv'
        if not os.path.exists(f): print('no data for',i); continue
        v=visits(f)
        if len(v)<45: continue
        m,e,x,use=weigh(v); s,c=np.sin(v['psi']),np.cos(v['psi']); u2,x2,p2,C2,_=clean(v,np.array([s*v['t']**2,c*v['t']**2]).T); T.append((i,len(v),m,e,x,*(2*p2[5:]),*(2*np.sqrt(np.diag(C2)[5:]))))
        Z.append([q[0]/q[1] for q in (weigh(v,angle=a,mirror=mi,dt=dt) for a,mi,dt in tracks)])
    with open('neighbours_new.csv','w') as f:
        f.write('gaia_dr4,visits,fake_mass,fake_mass_error,extra_noise_mas,accel_east,accel_north,accel_east_error,accel_north_error,sigma_72_paths\n')
        for t,z in zip(T,Z): f.write(f"{t[0]},{t[1]},"+','.join('%.4f'%q for q in t[2:])+','+' '.join('%.2f'%q for q in z)+'\n')
    z=np.array([t[2]/t[3] for t in T]); q=np.array(Z); a=np.array([np.hypot(t[5],t[6]) for t in T]); print(f'{len(T)} stars: scatter of mass/error {z.std():.2f}, highest {z.max():.1f}; {(z>=4.4).sum()} at +4.4 sigma or more; all {q.size} paths: {(q>=4.4).mean():.3%}; curved by 0.098 mas/yr2 or more: {(a>=.098).sum()}')
    # neighbours as reference: every star, then the target
    S=table(ids,CACHE); a,b=[],[]
    for i,v,res,e in S: c=common(S,v['t'],i); u=v.copy(); u['w']-=c[:,0]; a.append(weigh(v)[0]); b.append(weigh(u)[0])
    print(f'{len(S)} reference stars; common part per passage {c[c[:,2]>=5,0].std():.3f} mas; scatter of the fake masses {np.std(a):.3f} as they are, {np.std(b):.3f} with the common part removed')
    V=list(csv.DictReader(open(PARENT+'visits.csv'))); col=lambda n:np.array([float(r[n]) for r in V]); v=np.zeros(len(V),dtype=[('tid','i8'),('t','f8'),('psi','f8'),('pf','f8'),('w','f8'),('e','f8'),('mp','?')]); v['t'],v['psi'],v['pf'],v['w'],v['e']=col('year')-2017.5,np.radians(col('scan_angle_deg')),col('parallax_factor'),col('position_corrected_mas'),col('error_mas')
    c=common(S,v['t']); u=v.copy(); u['w']-=c[:,0]; k=abs(col('position_corrected_mas')-col('position_gaia_mas'))<.05
    for nm,s in (('all visits',k|True),('quiet visits only',k)): m0,m1=weigh(v[s]),weigh(u[s]); print(f'PM J08503-5848, {nm}: {m0[0]:.2f} +- {m0[1]:.2f} -> {m1[0]:.2f} +- {m1[1]:.2f} Suns ({(c[s,2]>=5).sum()} of {s.sum()} passages with a reference)')
