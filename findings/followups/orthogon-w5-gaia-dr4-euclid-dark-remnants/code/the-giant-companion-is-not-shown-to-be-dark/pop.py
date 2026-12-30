"""Fetch AstroSpectroSB1 orbits with a well measured speed swing, then their magnitudes, in parallel slices."""
import csv,sys
from concurrent.futures import ThreadPoolExecutor
from tap import tap
C='source_id,parallax,parallax_error,period,period_error,eccentricity,eccentricity_error,semi_major_axis,semi_major_axis_error,inclination,inclination_error,semi_amplitude_primary,semi_amplitude_primary_error,gof,significance'
tap(f"SELECT {C} FROM gaiadr4.nss_two_body_orbit WHERE solution_type='AstroSpectroSB1' AND semi_amplitude_primary>15*semi_amplitude_primary_error AND significance>25 AND parallax<1.5 AND parallax>0.05",'o.csv',50)
R=list(csv.DictReader(open('o.csv')));I=[r['source_id'] for r in R];print(len(I),flush=True)
def g(j):return tap("SELECT source_id,phot_g_mean_mag,bp_rp,tentative_parallax_bias,ag,ecl_lat FROM gaiadr4.gaia_source WHERE source_id IN ("+','.join(I[j:j+1500])+")",f'g_{j}.csv',60)
with ThreadPoolExecutor(5) as t:list(t.map(g,range(0,len(I),1500)))
