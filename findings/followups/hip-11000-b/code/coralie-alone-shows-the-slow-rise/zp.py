# CORALIE speeds of stars with the K2 line list, all periods of the instrument up to 2024
import std,csv,sys,numpy as np
from concurrent.futures import ThreadPoolExecutor
ed=[51100,52000,52700,53200,53700,54270,55000,55700,56300,56970,57500,58000,58500,59000,59500,60000,60400,60700]
with ThreadPoolExecutor(4) as p: B=list(p.map(lambda x:std.tap("SELECT target_name,t_min,snr,dp_id FROM ivoa.ObsCore WHERE dataproduct_type='spectrum' AND instrument_name='CORALIE' AND snr>10 AND obs_release_date<'2026-12-28' AND t_min>=%d AND t_min<%d"%x),zip(ed[:-1],ed[1:])))
D={}
for b in B:
    for r in b: D.setdefault(r['target_name'],[]).append(r)
era=lambda r:int(np.digitize(float(r['t_min']),[54271.5,56974.5]))
def ok(v): n=np.bincount([era(r) for r in v],minlength=3); return n[2]>=3 and max(n[0],n[1])>=3
D={k:v for k,v in D.items() if ok(v)}; print([len(b) for b in B],len(D),'stars with 3+ in the new and 3+ in an older period',flush=True)
def one(n):
    H=std.head(D[n][len(D[n])//2]['dp_id']); return n,H.get('ESO QC CCF MASK'),float(H.get('ESO QC CCF FWHM',99))
with ThreadPoolExecutor(24) as p: M=list(p.map(one,D))
K=[n for n,m,w in M if m in('K2','K5','K6') and w<11 and not(n.startswith('HD14635') or n=='HD128621')]; print(len(K),'with a K line list',flush=True); h=np.random.default_rng(3); L=[]
for n in K:
    for k in range(3):
        v=[r for r in D[n] if era(r)==k]; L+=[v[i] for i in h.permutation(len(v))[:(15,12,18)[k]]]
print(len(L),'headers',flush=True)
def job(r):
    H=std.head(r['dp_id']); g=lambda k:float(H['ESO QC '+k])
    try: return [r['target_name'],'%.5f'%g('BJD'),'%.0f'%float(H['SNR']),'%.2f'%(g('CCF RV')*1000),'%.2f'%(g('CCF RV ERROR')*1000),'%.3f'%g('CCF FWHM'),'%.2f'%g('CCF CONTRAST'),H['ESO QC CCF MASK'],'%.4f'%g('CCF BIS SPAN')]
    except Exception: return None
with ThreadPoolExecutor(24) as p: R=[r for r in p.map(job,L) if r]
csv.writer(open('zp.csv','w'),lineterminator='\n').writerows(R); print(len(R),'read')
