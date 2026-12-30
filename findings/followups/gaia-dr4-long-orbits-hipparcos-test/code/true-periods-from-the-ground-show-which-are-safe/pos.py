import csv
from tap import tap
from concurrent.futures import ThreadPoolExecutor
I=[r['gaia_dr4_id'] for r in csv.DictReader(open('orbits.csv'))]; B=[I[i:i+2500] for i in range(0,len(I),2500)]
def go(k):
    L=','.join(B[k]); a=tap(f'SELECT source_id,ra,dec,pmra,pmdec,parallax,phot_g_mean_mag FROM gaiadr4.gaia_source WHERE source_id IN ({L})',f'pos{k}.csv'); b=tap(f'SELECT source_id,solution_type,subtype,period,period_error,eccentricity,eccentricity_error,significance FROM gaiadr4.nss_two_body_orbit WHERE source_id IN ({L})',f'nss{k}.csv'); return a,b
with ThreadPoolExecutor(3) as p: print(list(p.map(go,range(len(B)))))
