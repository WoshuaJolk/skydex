# which repeating patterns fit the nine transit times, and what each says about later transits
import json,sys,numpy as np
from astropy.time import Time,TimeDelta
from astropy.coordinates import SkyCoord,EarthLocation
import astropy.units as u
EN=np.array([(9,1544.8579,7),(9,1561.2199,5),(36,2297.2147,5),(63,3017.1458,7),(63,3033.4998,8),(90,3753.1029,5),(90,3769.4612,5),(100,4080.3472,4),(100,4096.7049,6)])
def ours():
    R=json.load(open('tt.json')); o=[]
    for k in dict.fromkeys(tuple(r[0]) for r in R):
        z=[(r[2][0],r[3][0]) for r in R if tuple(r[0])==k and r[1]!='TARS']; o.append((k[0],np.median([a for a,b in z]),max(np.median([b for a,b in z])*1440,np.std([a for a,b in z])*1440,2.5)))
    return np.array(o)
W=sys.argv[1] if len(sys.argv)>1 else 'ours'; D=ours() if W=='ours' else EN
P0=16.357965; n=np.round((D[:,1]-3033.411)/P0); t,e=D[:,1],D[:,2]/1440; NF=87
def lin(cols,m=None):
    A=np.column_stack([np.ones(len(n)),n]+cols)/e[:,None]; c,_,_,_=np.linalg.lstsq(A,t/e,rcond=None); r=(t/e-A@c); V=np.linalg.pinv(A.T@A); return c,(r**2).sum(),V
c,x,V=lin([]); print(W,'cycle numbers',n.astype(int).tolist()); print('even spacing: chi2 %.0f for 7, offsets in minutes'%x,((t-c[0]-c[1]*n)*1440).round(0).tolist(),'errors',(e*1440).round(1).tolist())
rows=[]
for Pm in np.exp(np.arange(np.log(150),np.log(8000),.0015)):   # period of the pattern in days
    w=2*np.pi*P0/Pm; c,x,V=lin([np.sin(w*n),np.cos(w*n)]); g=np.array([1,NF,np.sin(w*NF),np.cos(w*NF)]); rows.append((Pm,x,np.hypot(c[2],c[3])*1440,c[1],g@c,np.sqrt(g@V@g)*1440))
R=np.array(rows); b=R[:,1].min(); print('one sine: best chi2 %.1f for %d times and 5 numbers'%(b,len(t)))
i=np.where((R[1:-1,1]<R[:-2,1])&(R[1:-1,1]<R[2:,1]))[0]+1; ok=R[R[:,1]<b+9]
print('separate patterns within 9 of the best, size of the shifts below 10 h:'); k=[j for j in i if R[j,1]<b+9 and R[j,2]<600]
utc=lambda x:(Time(x+2457000,format='jd',scale='tdb')-TimeDelta(DEL,format='jd')).utc.iso[:16]
loc=SkyCoord(167.641071,-23.202463,unit='deg'); DEL=Time(2461456.6,format='jd',scale='tdb',location=EarthLocation.from_geocentric(0,0,0,u.m)).light_travel_time(loc).to_value('day')
for j in k: print('  pattern %6.0f d chi2 %.1f shifts up to %.0f min | Feb 2027 at %s UTC, +- %.0f min; %+.0f min against even spacing'%(R[j,0],R[j,1],R[j,2],utc(R[j,4]),R[j,5],(R[j,4]-3033.411-NF*P0)*1440))
G=ok[ok[:,2]<600]; print('%d patterns; forecast from %s to %s'%(len(k),utc(G[:,4].min()),utc(G[:,4].max()))); w=np.exp(-.5*(G[:,1]-b)); h=np.random.default_rng(1); s=h.choice(len(G),200000,p=w/w.sum()); f=G[s,4]+h.normal(0,1,200000)*G[s,5]/1440; q=np.percentile(f,[2.5,16,50,84,97.5]); print('weighted by fit: middle 68%% %s to %s, 95%% %s to %s'%(utc(q[1]),utc(q[3]),utc(q[0]),utc(q[4]))); en=2461456.684+DEL-2457000; print('entry forecast 04:25 +- 25 min: share of our forecasts inside %.0f%%'%(100*(abs(f-en)<25/1440).mean()))
json.dump([[float(a) for a in R[j]] for j in k],open('pat_%s.json'%W,'w'))
