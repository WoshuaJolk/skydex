import orb,numpy as np,pandas as pd
from orb import aq
C="n.source_id,n.solution_type,n.period,n.period_error,n.t_periastron,n.t_periastron_error,n.eccentricity,n.eccentricity_error,n.inclination,n.inclination_error,n.arg_periastron,n.arg_periastron_error,n.pos_ascending_node,n.semi_major_axis,n.semi_major_axis_error,n.parallax,n.parallax_error,n.significance,n.gof,n.flags,n.rv_used,g.phot_g_mean_mag,g.grvs_mag,g.teff,g.ruwe"
def tab(w,top=''):
    d=pd.DataFrame(aq(f"SELECT {top} {C} FROM gaiadr4.nss_two_body_orbit n JOIN gaiadr4.gaia_source g ON g.source_id=n.source_id WHERE {w}",tries=2))
    for c in d.columns:
        if c not in('source_id','solution_type','flags'):d[c]=pd.to_numeric(d[c],errors='coerce')
    d['Kp']=29.7847*d.semi_major_axis/d.parallax*365.25/d.period*np.sin(np.radians(d.inclination))/np.sqrt(1-d.eccentricity**2);return d
if __name__=='__main__':
    t=tab("n.source_id IN (2091067362782109440,5657994653655153408,6338423851089642752,772129433561390976,838400126104355456,4274206214370247936)");t.to_csv('targ.csv',index=False);print(t.T.to_string())
    try:
        c=tab("n.solution_type='Orbital' AND g.phot_g_mean_mag BETWEEN 15 AND 16.3 AND n.significance>40 AND n.period BETWEEN 200 AND 1500 AND n.semi_major_axis/n.parallax*365.25/n.period>0.55 AND g.teff BETWEEN 4400 AND 5900");c.to_csv('pool.csv',index=False);print(len(c));print(c[['period','semi_major_axis','parallax','Kp','phot_g_mean_mag','teff','significance']].describe().to_string())
    except Exception as e:print(repr(e)[:300])
