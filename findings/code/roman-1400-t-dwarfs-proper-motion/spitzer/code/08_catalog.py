"""Cross-check, chosen after seeing the result: the measured sources in the published DeepDrill forced-photometry catalog (IRSA)"""
import requests,io; from sp import *
r=pd.read_csv(os.path.join(OUT,'result.csv')); T=targets().set_index('name'); o=[]
w=' or '.join(f"(ra between {T.ra_deg_video[n]-.0004:.5f} and {T.ra_deg_video[n]+.0004:.5f} and dec between {T.dec_deg_video[n]-.0004:.5f} and {T.dec_deg_video[n]+.0004:.5f})" for n in r.name)
q=requests.post('https://irsa.ipac.caltech.edu/TAP/sync',data=dict(REQUEST='doQuery',LANG='ADQL',FORMAT='csv',QUERY='select ra,dec,model,f_ch1,f_err_ch1,f_ch2,f_err_ch2,mag_j_video,mag_ch1,mag_ch2 from deepdrillphot where '+w),timeout=300)
c=pd.read_csv(io.StringIO(q.text))
for n in r.name:
    d=np.hypot((c.ra-T.ra_deg_video[n])*np.cos(np.radians(T.dec_deg_video[n])),c.dec-T.dec_deg_video[n])*3600; m=r[r.name==n].iloc[0]
    for i in d[d<1].index: o.append(dict(name=n,sep=d[i],ours_36=m.f1,ours_45=m.f2,**{k:c[k][i] for k in c.columns[2:]}))
d=pd.DataFrame(o); d['c36_45']=d.mag_ch1-d.mag_ch2+0.467; d["m36_minus_j"]=[a-r.j_ab[r.name==n].iloc[0] for a,n in zip(d.mag_ch1,d.name)]; print(d.round(3).to_string()); d.round(3).to_csv(os.path.join(OUT,'catalog_check.csv'),index=False)
