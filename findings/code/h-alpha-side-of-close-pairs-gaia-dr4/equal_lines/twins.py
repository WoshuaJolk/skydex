"""Test: BOTH stars of a pair carry the SAME spectrum (same line, same height for their brightness). Does the shift stay zero?
Noise-free visits from each pair's own mean spectrum, own scan angles, own geometry; then analysis 4 (fourth_analysis/measure.py) unchanged. Analyses 1 and 2: twins2.py.
b_twin4 is in the units of b4 in the two tables. Run in the folder of the two tables, with the Gaia files in dl/."""
import sys,numpy as np,pandas as pd,warnings; warnings.filterwarnings('ignore')
sys.path.insert(0,'fourth_analysis')
import measure as raw4
P=''; O=[]
for f in('emission_pairs.csv','control_pairs.csv'):
    for r in pd.read_csv(P+f,dtype={'gaia_dr4_id':str}).itertuples():
        try:
            V,A=raw4.load(r.gaia_dr4_id); Y,s=raw4.align(V); m=np.median(Y,0); q=r.flux_ratio/(1+r.flux_ratio); w=r.sep_mas*np.cos(np.radians(r.pa_deg)-A)/58.93; N=[]
            g=lambda x:np.interp(x,raw4.U,m)
            for (u,_),d in zip(V,w):
                k=(u>7.6)&(u<46.4); N.append((u[k],(1-q)*g(u[k]+q*d)+q*g(u[k]-(1-q)*d)))
            x=raw4.slope(r.gaia_dr4_id,r.pa_deg,r.sep_mas,V=(N,A),nb=20)
            O.append(dict(id=r.gaia_dr4_id,set=f[:3],b_twin4=x['b'],n=len(A)))
        except Exception as e: print(r.gaia_dr4_id,repr(e)[:120])
pd.DataFrame(O).to_csv('equal_lines/twins.csv',index=False); print('done',len(O))
