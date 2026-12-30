"""Other Be stars: Jaschek & Egret catalogue (VizieR III/67A), matched to Gaia DR4 at G 8.0-9.6; raw Gaia passes"""
import csv,requests,os,subprocess
from concurrent.futures import ThreadPoolExecutor
if not os.path.exists('be_gaia.csv'):
    x=requests.get('https://vizier.cfa.harvard.edu/viz-bin/asu-tsv?-source=III/67A&-out.add=_RAJ,_DEJ&-out=BeStar,HD,Vmag,SpType&-out.max=3000',timeout=60).text.split('\n');x=[l.split('\t') for l in x if l and l[0]!='#'];h=x[0];S=[dict(zip(h,[v.strip() for v in l])) for l in x[3:] if len(l)==len(h)];S=[s for s in S if s['Vmag'] and 8.<=float(s['Vmag'])<=9.9 and s['_RAJ2000']];print(len(S),'Be stars with V 8.0-9.9')
    def q(k):
        w=' OR '.join("1=CONTAINS(POINT('ICRS',ra,dec),CIRCLE('ICRS',%s,%s,0.003))"%(s['_RAJ2000'],s['_DEJ2000'].lstrip('+')) for s in S[k:k+25]);f=f'be_{k}.csv';subprocess.run(['python','tap.py',f,f"SELECT source_id,ra,dec,phot_g_mean_mag,bp_rp,parallax,ruwe,astrometric_matched_transits FROM gaiadr4.gaia_source WHERE phot_g_mean_mag BETWEEN 8.0 AND 9.6 AND ({w})"],capture_output=True);r=list(csv.DictReader(open(f))) if os.path.exists(f) else [];os.path.exists(f) and os.remove(f);return r
    with ThreadPoolExecutor(6) as t:R=sum(t.map(q,range(0,len(S),25)),[])
    R=list({r['source_id']:r for r in R if r['source_id']!='3131822364779745536'}.values());w=csv.DictWriter(open('be_gaia.csv','w'),R[0].keys());w.writeheader();w.writerows(R)
R=[r for r in csv.DictReader(open('be_gaia.csv')) if r['ruwe'] and float(r['ruwe'])<1.4 and int(r['astrometric_matched_transits'])>=60 and float(r['parallax'] or 0)>.2];print(len(R),'usable')
def get(r):
    i=r['source_id'];p=f'ea/{i}.csv'
    if os.path.exists(p) and os.path.getsize(p)>5000:return i
    try:
        c=requests.get('https://gea.esac.esa.int/data-server/data?FORMAT=csv&RELEASE=Gaia+DR4&DATA_STRUCTURE=DATAMODEL_STANDARD&RETRIEVAL_TYPE=EPOCH_ASTROMETRY&ID=Gaia+DR4+'+i,timeout=60).content
        if len(c)>5000:open(p,'wb').write(c);return i
    except Exception:return None
with ThreadPoolExecutor(8) as t:k=[i for i in t.map(get,R[:80]) if i]
open('be.csv','w').write('id\n'+'\n'.join(k)+'\n');print(len(k))
