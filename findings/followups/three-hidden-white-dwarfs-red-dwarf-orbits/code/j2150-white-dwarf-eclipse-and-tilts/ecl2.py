# J2150: eclipse of the white dwarf in blue light. ZTF g, r and Gaia BP, G, RP; two waves per orbit and season removed, box at the expected time, every other phase as control
import json,csv,re,numpy as np
from astropy.time import Time
from astropy.coordinates import SkyCoord,EarthLocation
from geo import geo,star
O=json.load(open('rv.json'))['J2150']; P,Ta=O['P'],O['Ta']; G=geo('J2150',O); D=G['dur']
pos=SkyCoord(327.61362,-12.46978,unit='deg'); pal=EarthLocation.from_geodetic(-116.8650,33.3558,1712)
S={}
for k,v in json.load(open('ztf_J2150.json')).items():
    m=v['meta']; L=v['lc']; t=Time([x['mjd'] for x in L],format='mjd',scale='utc',location=pal); b=(t.tdb+t.light_travel_time(pos)).jd-2457000+15/86400; S.setdefault('ZTF '+m['filter'][1],[]).append((m['fieldid'],b,np.array([x['mag'] for x in L]),np.array([x['magerr'] for x in L])))
E={'G':[],'BP':[],'RP':[]}
for r in csv.DictReader(open('ep/EPOCH_PHOTOMETRY.6843893501273424768')):
    for b,(tk,fk) in dict(G=('g_obs_time','g_flux'),BP=('bp_obs_time','bp_flux'),RP=('rp_obs_time','rp_flux')).items():
        if r[fk] and r[tk]: E[b].append((float(r[tk])-1802.5,-2.5*np.log10(float(r[fk])),1.0857*float(r[fk+'_error'])/float(r[fk])))
for b,x in E.items(): x=np.array(x); S['Gaia '+b]=[(0,*x.T)]
def prep(L,amp=2):
    t=np.concatenate([x[1] for x in L]); m=np.concatenate([x[2] for x in L]); g=np.concatenate([[f'{x[0]}_{int((q-1150)//365.25) if len(L)>1 else 0}' for q in x[1]] for x in L]); return t,m,g
def design(t,g,box):
    cols=[(g==u)*1. for u in np.unique(g)]; yr=((t-1150)//365.25).astype(int)
    for y in np.unique(yr):
        k=yr==y
        if k.sum()>=25: cols+=[k*f(2*np.pi*t/P) for f in(np.cos,np.sin)]
    if not any((yr==y).sum()>=25 for y in np.unique(yr)): cols+=[f(2*np.pi*t/P) for f in(np.cos,np.sin)]
    cols+=[f(4*np.pi*t/P) for f in(np.cos,np.sin)]; return np.c_[np.array(cols).T,box]
def dep(t,m,g,ph,w,inj=0):
    x=(t-Ta)/P-ph; x=(x-np.round(x))*P; box=(abs(x)<w/2)*1.; y=m+inj*box; A=design(t,g,box); k=np.ones(len(t),bool)
    if box.sum()<2: return np.nan,np.nan,int(box.sum())
    for _ in range(8):
        c=np.linalg.lstsq(A[k],y[k],rcond=None)[0]; r=y-A@c; sd=max(1.4826*np.median(abs(r[k])),r[k&(box==0)].std() if (k&(box==0)).sum() else 0); k=(abs(r)<4*sd)|(box>0)
    C=np.linalg.pinv(A[k].T@A[k]); return c[-1],np.sqrt(C[-1,-1])*sd,int(box.sum())
print('half-orbit geometry: longest eclipse %.1f min; timing error at BTJD 1300/2500: %.0f / %.0f min'%(D*1440,*[1440*np.hypot(O['eTa'],(x-O['Ta'])/P*O['eP']) for x in(1300,2500)]))
if __name__=='__main__':
    out={}
    for b,L in S.items():
        t,m,g=prep(L); d,e,n=dep(t,m,g,.75,D*.85); d2,e2,n2=dep(t,m,g,.25,D*.85); N=np.array([dep(t,m,g,p,D*.85) for p in np.arange(0,1,.01) if min(abs(p-.75),abs(p-.25))>.06]); ok=N[:,2]>=max(3,n//3); z=N[ok,0]/N[ok,1]
        sc=[dep(t,m,g,.75+s/1440/P,D*.85)[0]*1000 for s in range(-16,17,4)]; i=dep(t,m,g,.75,D*.85,inj=.09)[0]; print('%s: %d points, %d in the window: eclipse depth %.1f +- %.1f mmag | other phases: scatter %.1f mmag, z scatter %.2f | shift -16..16 min: %s | planted 90: +%.1f | half a turn away %.1f+-%.1f (%d)'%(b,len(t),n,1e3*d,1e3*e,1e3*N[ok,0].std(),z.std(),np.round(sc).tolist(),1e3*(i-d),1e3*d2,1e3*e2,n2)); out[b]=(d,e*max(1,z.std()),n)
    json.dump(out,open('ecl2.json','w'))
