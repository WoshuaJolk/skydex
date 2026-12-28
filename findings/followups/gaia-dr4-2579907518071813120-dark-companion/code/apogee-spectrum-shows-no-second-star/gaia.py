"""Gaia DR3 signs of duplicity for the target and the control stars (IRSA)"""
import pandas as pd,re,requests,io
from concurrent.futures import ThreadPoolExecutor
P=pd.read_csv('peaks.csv').groupby('id').agg(z=('z','max'),set=('set','first')).reset_index()
def pos(i):
    a=re.match(r'2M(\d\d)(\d\d)(\d{4})([+-])(\d\d)(\d\d)(\d\d)',i).groups();return 15*(int(a[0])+int(a[1])/60+int(a[2])/360000),(1 if a[3]=='+' else -1)*(int(a[4])+int(a[5])/60+int(a[6])/3600)
def q(s):
    for _ in range(3):
        try:return pd.read_csv(io.StringIO(requests.get('https://irsa.ipac.caltech.edu/TAP/sync',params=dict(QUERY=s,FORMAT='csv'),timeout=90).text))
        except Exception as e:err=e
    return pd.DataFrame()
def f(r):
    ra,de=pos(r.id);c=f"CIRCLE('ICRS',{ra},{de},0.0008)"
    x=q(f"SELECT source_id,phot_g_mean_mag,parallax,ruwe,radial_velocity_error,rv_nb_transits,rv_chisq_pvalue,non_single_star FROM gaia_dr3_source WHERE CONTAINS(POINT('ICRS',ra,dec),{c})=1")
    return dict(id=r.id,set=r.set,z=round(r.z,1),**(x.sort_values('phot_g_mean_mag').iloc[0].to_dict() if len(x) and 'ruwe' in x else {}))
if __name__=='__main__':

    with ThreadPoolExecutor(12) as p:d=pd.DataFrame(list(p.map(f,P.itertuples()))).sort_values('z')
    d['source_id']=d.source_id.map(lambda x:'%d'%x if x==x else '');d.to_csv('gaia.csv',index=False);print(d.to_string())
