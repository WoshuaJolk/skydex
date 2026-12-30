from load import cat; from tap import tap; from concurrent.futures import ThreadPoolExecutor
I=','.join(sorted({r['gaia'] for r in cat() if r['gaia']}))
Q={'gs':'SELECT * FROM gaiadr4.gaia_source WHERE source_id IN (%s)'%I}
for t in('nss_two_body_orbit','nss_acceleration_astro','nss_non_linear_spectro','vari_eclipsing_binary','vari_planetary_transit','gaia_exoplanet_candidates','nss_vim_fl'): Q[t]=f'SELECT * FROM gaiadr4.{t} WHERE source_id IN ({I})'
def go(k):
    try: return k,tap(Q[k],k+'.csv')
    except Exception as e: return k,repr(e)[:100]
with ThreadPoolExecutor(4) as p: print(list(p.map(go,Q)))
