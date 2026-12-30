# for stars seen by CORALIE both in 2004-06 and in 2016-20: read header speeds
import std,csv,json,numpy as np
from concurrent.futures import ThreadPoolExecutor
A=[]
for lo,hi in((53090,53950),(57540,58930)):
    for k in range(8):
        a,b=lo+(hi-lo)*k/8,lo+(hi-lo)*(k+1)/8
        A+=std.tap("SELECT target_name,t_min,snr,dp_id,s_ra,s_dec FROM ivoa.ObsCore WHERE dataproduct_type='spectrum' AND instrument_name='CORALIE' AND snr>10 AND obs_release_date<'2026-12-28' AND t_min>=%.3f AND t_min<%.3f"%(a,b))
print(len(A),'spectra'); D={}
for r in A: D.setdefault(r['target_name'],[[],[]])[float(r['t_min'])>55000].append(r)
D={k:v for k,v in D.items() if min(len(v[0]),len(v[1]))>=3}; print(len(D),'stars with 3+ in both')
h=np.random.default_rng(1); names=sorted(D); names=[names[i] for i in h.permutation(len(names))]; L=[]
for n in names:
    for v in D[n]: L+=[v[i] for i in h.permutation(len(v))[:8]]
print(len(L),'headers to read',flush=True)
def job(r):
    H=std.head(r['dp_id']); g=lambda k:float(H['ESO QC '+k])
    try: return [r['target_name'],g('BJD'),float(H['SNR']),g('CCF RV')*1000,g('CCF RV ERROR')*1000,g('CCF FWHM'),g('CCF CONTRAST'),H['ESO QC CCF MASK'],g('BERV'),r['dp_id']]
    except Exception as e: return None
with ThreadPoolExecutor(24) as p: R=[r for r in p.map(job,L) if r]
print(len(R),'read'); csv.writer(open('std_all.csv','w'),lineterminator='\n').writerows(R)
