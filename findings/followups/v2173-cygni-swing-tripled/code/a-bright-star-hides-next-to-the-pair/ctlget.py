import pandas as pd,subprocess,os,ep
from orb import aq
from concurrent.futures import ThreadPoolExecutor
try:raise RuntimeError("use dr3 list")
except Exception as e:
    print('dr4 fail',e);d=pd.DataFrame(aq("select v.source_id,v.frequency,g.phot_g_mean_mag g,g.ruwe,g.ipd_gof_harmonic_amplitude a,g.ipd_gof_harmonic_phase ph from gaiadr3.vari_eclipsing_binary v join gaiadr3.gaia_source g using(source_id) where g.phot_g_mean_mag<8.0 and v.frequency>0.8"))
d.to_csv('ctl.csv',index=False);print(len(d));print(d.head(60).to_string());os.makedirs('ca',exist_ok=True)
def f(s):
    subprocess.run(['curl','-s','-m','50','-o',f'ca/{s}.csv',f'https://gea.esac.esa.int/data-server/data?ID=Gaia+DR4+{s}&RETRIEVAL_TYPE=EPOCH_ASTROMETRY&FORMAT=csv&RELEASE=Gaia+DR4&DATA_STRUCTURE=DATAMODEL_STANDARD'])
    return ep.get(s)
with ThreadPoolExecutor(8) as p:
    for r in p.map(f,[s for s in d.source_id if s!='1976448708737194112'][:32]):print(*r,end=' ; ',flush=True)
