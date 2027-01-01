import pandas as pd,numpy as np
from fetch_cut import POS
def load(k):
    g=pd.read_csv(f'tables/gaia_{k}.csv'); G,c=g.phot_g_mean_mag,(g.phot_bp_mean_mag-g.phot_rp_mean_mag)
    c=c.fillna(c.median()); g['BPRP']=c
    V=G+0.02704-0.01424*c+0.2156*c**2-0.01426*c**3        # Gaia EDR3 -> Johnson V (Riello 2021), sign handled: G-V=-0.02704+...
    BV=np.interp(c,[-.3,0,.33,.6,.82,1.0,1.25,1.6,2.0,2.5,3.5],[-.25,0,.25,.48,.66,.85,1.03,1.32,1.5,1.55,1.8])
    g['V']=V; g['B']=V+BV; r,d=POS[k]; g['x']=(g.ra-r)*np.cos(np.radians(d))*3600; g['y']=(g.dec-d)*3600; g['r']=np.hypot(g.x,g.y); return g
if __name__=='__main__':
    for k in POS:
        g=load(k).sort_values('r'); print(k,len(g)); print(g[(g.r<25)&(g.B<20.5)][['x','y','r','phot_g_mean_mag','BPRP','B','phot_variable_flag']].round(2).head(22).to_string(index=False))
