"""Real stars to test the bend on: Gaia orbits whose second light is known from the speeds (nss_masses), and orbits with no second light"""
import csv,requests,os
from concurrent.futures import ThreadPoolExecutor
o=[]
for f,k in(('bin.csv','light'),('dark.csv','dark')):
    seen=set();c=[]
    for r in csv.DictReader(open(f)):
        m1,m2,fr,a,e,P=[float(r[x]) for x in('m1','m2','fluxratio','semi_major_axis','eccentricity','period')];q=m2/(m1+m2);F=max(fr,0)/(1+max(fr,0));sep=a/max(q-F,.02)*(1+e)
        if r['source_id'] in seen or not 300<P<2000 or not 38<sep<85 or 'SB' not in r['combination_method'] or (k=='light' and float(r['fluxratio_lower'])<.02):continue
        seen.add(r['source_id']);c.append((r['source_id'],k,m1,m2,round(fr,4),r['fluxratio_lower'],r['fluxratio_upper'],P,e,a,r['parallax'],round(sep)))
    c.sort(key=lambda x:float(x[6])-float(x[5]));print(k,len(c));o+=c[:9]
def get(i):
    r=requests.get('https://gea.esac.esa.int/data-server/data?FORMAT=csv&RELEASE=Gaia+DR4&DATA_STRUCTURE=DATAMODEL_STANDARD&RETRIEVAL_TYPE=EPOCH_ASTROMETRY&ID=Gaia+DR4+'+i,timeout=45);open(f'ea/{i}.csv','wb').write(r.content);return len(r.content)
os.makedirs('ea',exist_ok=True)
with ThreadPoolExecutor(6) as t:n=list(t.map(get,[x[0] for x in o]))
csv.writer(open('real.csv','w')).writerows([('id','kind','m1','m2','fluxratio','low','high','P','e','a','plx','sep')]+[x for x,k in zip(o,n) if k>5000]);print(len(o),n)
