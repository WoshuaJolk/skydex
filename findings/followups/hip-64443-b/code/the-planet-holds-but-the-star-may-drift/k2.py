# more K2-template stars: 3+ spectra both before 2007.3 (old instrument) and in 2015-20 (new one); all their spectra
import std,csv,json,numpy as np
from concurrent.futures import ThreadPoolExecutor
ed=[(51100,52200),(52200,53000),(53000,53600),(53600,54270),(56980,57500),(57500,58000),(58000,58500),(58500,58930)]
with ThreadPoolExecutor(4) as p: B=list(p.map(lambda x:std.tap("SELECT target_name,t_min,snr,dp_id FROM ivoa.ObsCore WHERE dataproduct_type='spectrum' AND instrument_name='CORALIE' AND snr>8 AND obs_release_date<'2026-12-28' AND t_min>=%d AND t_min<%d"%x),ed))
D={}
for k,b in enumerate(B):
    for r in b: D.setdefault(r['target_name'],[[],[]])[k>3].append(r)
D={k:v for k,v in D.items() if min(map(len,v))>=3}; print([len(b) for b in B],len(D),'stars with 3+ in both',flush=True)
def one(n):
    H=std.head(D[n][1][0]['dp_id']); return n,H.get('ESO QC CCF MASK'),float(H.get('ESO QC CCF FWHM',99))
with ThreadPoolExecutor(24) as p: M=list(p.map(one,D))
K=[n for n,m,w in M if m=='K2' and w<10]; print(len(K),'with the K2 template and narrow lines'); h=np.random.default_rng(2); L=[]
for n in K:
    for v in D[n]: L+=[v[i] for i in h.permutation(len(v))[:20]]
print(len(L),'headers',flush=True)
def job(r):
    H=std.head(r['dp_id']); g=lambda k:float(H['ESO QC '+k])
    try: return [r['target_name'],g('BJD'),float(H['SNR']),g('CCF RV')*1000,g('CCF RV ERROR')*1000,g('CCF FWHM'),g('CCF CONTRAST'),H['ESO QC CCF MASK'],g('BERV'),r['dp_id']]
    except Exception: return None
with ThreadPoolExecutor(24) as p: R=[r for r in p.map(job,L) if r]
csv.writer(open('k2.csv','w'),lineterminator='\n').writerows(R); print(len(R),'read')
