# Step 1 (needs the internet, about 5 minutes): every Gaia DR4 star with a measured speed toward us, nearer than 1,000 parsecs,
# whose straight-line path comes within 12 parsecs of a spacecraft. Then follows each one through the Milky Way and
# writes shortlist.csv (passes within 1.35 parsecs in 5 million years) and stars.csv (Gaia's numbers for those stars).
import os,glob,sys,numpy as np,pandas as pd
import archive
from galaxy import meet
from probes import P
C="source_id,ra,dec,parallax,parallax_error,pmra,pmra_error,pmdec,pmdec_error,radial_velocity_error,rv_nb_transits,rv_expected_sig_to_noise,ruwe,phot_g_mean_mag,ipd_frac_multi_peak"
def cond(w,lim=12):
    x,y,z=w; e=f"(ke-({-x:.5f}*sa+{y:.5f}*ca))"; n=f"(kn-({-x:.5f}*ca*sd-{y:.5f}*sa*sd+{z:.5f}*cd))"; r=f"(rv-({x:.5f}*ca*cd+{y:.5f}*sa*cd+{z:.5f}*sd))"
    return f"({r}<0 AND ({e}*{e}+{n}*{n})*(1000000.0/(plx*plx))<{lim*lim}*({e}*{e}+{n}*{n}+{r}*{r}))"
W=" OR ".join(cond(P[n][0]) for n in P).replace('--','+').replace('+-','-')
def q(a,b): return f"SELECT {C},rv FROM (SELECT {C},parallax AS plx,COS(RADIANS(ra)) AS ca,SIN(RADIANS(ra)) AS sa,COS(RADIANS(dec)) AS cd,SIN(RADIANS(dec)) AS sd,4.74047*pmra/parallax AS ke,4.74047*pmdec/parallax AS kn,radial_velocity AS rv FROM gaiadr4.gaia_source WHERE source_id BETWEEN {a} AND {b} AND radial_velocity IS NOT NULL AND parallax>1) AS s WHERE {W}"
os.chdir(os.path.dirname(os.path.abspath(__file__))); os.makedirs('raw',exist_ok=True); M=12*2**59; N=24
Q={f'raw/s{i:02d}':q(M*i//N,M*(i+1)//N-1) for i in range(N)}; Q={k:v for k,v in Q.items() if not os.path.exists(k+'.csv')}   # finished pieces are not asked for twice
archive.many(Q)
G=pd.concat([pd.read_csv(f,dtype={'source_id':str}) for f in sorted(glob.glob('raw/s*.csv'))]).drop_duplicates('source_id').rename(columns={'rv':'radial_velocity'}); print('stars within 12 parsecs of a path:',len(G)); O=[]
for p in P:
    d,t,v=meet(G.ra,G.dec,G.parallax,G.pmra,G.pmdec,G.radial_velocity,P[p][0]); b=G[['source_id']].copy(); b['probe']=p; b['d']=d; b['t']=t; O.append(b[(t>0)&(t<5000)&(d<1.35)])
O=pd.concat(O).merge(G,on='source_id')
O=O[(O.rv_expected_sig_to_noise>=10)&(O.rv_nb_transits>=3)&(O.radial_velocity.abs()<400)&(O.parallax/O.parallax_error>50)].sort_values(['probe','t'])
O[['source_id','probe','t','d']].round(4).to_csv('shortlist_new.csv',index=False); G[G.source_id.isin(O.source_id)].to_csv('stars_new.csv',index=False); print('shortlist:',len(O),'passes by',O.source_id.nunique(),'stars')
