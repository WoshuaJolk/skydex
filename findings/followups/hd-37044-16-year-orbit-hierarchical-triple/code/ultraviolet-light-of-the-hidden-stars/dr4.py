import io,contextlib,numpy as np,requests,sys,time
with contextlib.redirect_stdout(io.StringIO()): exec(open('rich.py').read())
ids=sorted(set(R['id'])|set(A['id']))
print(len(ids),flush=True)
def q(s):
    for k in range(4):
        r=requests.post('https://gea.esac.esa.int/tap-server/tap/sync',data=dict(REQUEST='doQuery',LANG='ADQL',FORMAT='csv',QUERY=s),timeout=40)
        if r.ok and 'source_id' in r.text[:200]:return r.text
        print(r.status_code,__import__('re').sub('<[^>]*>','',r.text)[-250:].strip(),flush=True);time.sleep(3)
    sys.exit(1)
open('dr4.csv','w').write(q("select source_id,ruwe,radial_velocity_error,radial_velocity_origin,rv_renormalised_gof,phot_variable_flag,phot_variable_best_class,vbroad,phot_g_mean_mag from gaiadr4.gaia_source where source_id in (%s)"%','.join(ids)))

