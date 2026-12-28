import requests,json,pandas as pd,sys,concurrent.futures as cf,time
f=sys.argv[1];d=pd.read_csv(f+'.csv');t0=time.time()
def one(r):
    p=dict(service='Mast.Galex.Catalog',format='json',params=dict(ra=r.ra-9*r.pmra/3.6e6/__import__('math').cos(r.dec/57.29578),dec=r.dec-9*r.pmdec/3.6e6,radius=.0012))
    for _ in range(2):
        try:
            j=requests.post('https://mast.stsci.edu/api/v0/invoke',data=dict(request=json.dumps(p)),timeout=40).json()
            if j['status']=='COMPLETE':return [(r.source_id,x['survey'],x['nuv_exptime'],x['nuv_mag'],x['nuv_magerr'],x['e_bv'],x['nuv_artifact'],x['fov_radius'],x['distance_arcmin']*60) for x in j['data']]
        except Exception as e:pass
    return [(r.source_id,'FAIL')+(None,)*7]
with cf.ThreadPoolExecutor(5) as ex:o=[y for x in ex.map(one,d.itertuples()) for y in x]
o=pd.DataFrame(o,columns='source_id survey nexp nuv enuv ebv flag fov sep'.split());o.to_csv(f+'_nuv.csv',index=False);print(f,len(d),o.source_id.nunique(),(o.survey=='FAIL').sum(),round(time.time()-t0))
