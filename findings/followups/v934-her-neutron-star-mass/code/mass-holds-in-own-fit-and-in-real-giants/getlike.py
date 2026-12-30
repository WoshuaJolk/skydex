"""24 M giants like V934 Her (brightness, colour, parallax) without sign of a companion (RUWE below 1.6): raw Gaia passes"""
import csv,requests,os,numpy as np
from concurrent.futures import ThreadPoolExecutor
R=[r for r in csv.DictReader(open('like.csv')) if r['ruwe'] and float(r['ruwe'])<1.6 and r['radial_velocity_error']];print(len(R),'of',sum(1 for _ in open('like.csv'))-1);R.sort(key=lambda r:abs(float(r['phot_g_mean_mag'])-6.78)+abs(float(r['bp_rp'])-2.21)+.3*abs(float(r['parallax'])-1.75))
os.makedirs('ea',exist_ok=True)
def get(r):
    i=r['source_id'];p=f'ea/{i}.csv'
    if os.path.exists(p) and os.path.getsize(p)>5000:return True
    try:
        c=requests.get('https://gea.esac.esa.int/data-server/data?FORMAT=csv&RELEASE=Gaia+DR4&DATA_STRUCTURE=DATAMODEL_STANDARD&RETRIEVAL_TYPE=EPOCH_ASTROMETRY&ID=Gaia+DR4+'+i,timeout=50).content;open(p,'wb').write(c);return len(c)>5000
    except Exception:return False
with ThreadPoolExecutor(9) as t:k=list(t.map(get,R[:26]))
csv.writer(open('ctl.csv','w')).writerows([('id','G','bp_rp','plx','ruwe')]+[(r['source_id'],r['phot_g_mean_mag'],r['bp_rp'],r['parallax'],r['ruwe']) for r,q in zip(R,k) if q]);print(sum(k))
