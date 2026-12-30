"""Control stars: single stars as bright as HD 259440 (G 8.5-9.3), random order; raw Gaia passes. Argument: how many"""
import csv,requests,os,sys
from concurrent.futures import ThreadPoolExecutor
R=sorted(csv.DictReader(open('like.csv')),key=lambda r:int(r['random_index']));R=[r for r in R if r['source_id']!='3131822364779745536'][:int(sys.argv[1])];os.makedirs('ea',exist_ok=True)
def get(r):
    i=r['source_id'];p=f'ea/{i}.csv'
    if os.path.exists(p) and os.path.getsize(p)>5000:return True
    try:
        c=requests.get('https://gea.esac.esa.int/data-server/data?FORMAT=csv&RELEASE=Gaia+DR4&DATA_STRUCTURE=DATAMODEL_STANDARD&RETRIEVAL_TYPE=EPOCH_ASTROMETRY&ID=Gaia+DR4+'+i,timeout=50).content
        if len(c)>5000:open(p,'wb').write(c)
        return len(c)>5000
    except Exception:return False
with ThreadPoolExecutor(12) as t:k=list(t.map(get,R))
csv.writer(open('ctl.csv','w')).writerows([('id','G','bp_rp','plx','ruwe')]+[(r['source_id'],r['phot_g_mean_mag'],r['bp_rp'],r['parallax'],r['ruwe']) for r,q in zip(R,k) if q]);print(sum(k),'of',len(R))
