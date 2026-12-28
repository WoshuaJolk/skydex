"""Fetch the inputs: author's bundle (Zenodo 25111993, compiled here), ASAS-3, ASAS-SN V3, Harvard plates."""
import requests,io,zipfile,subprocess,time,os
import pandas as pd
H=os.path.dirname(os.path.abspath(__file__))
b=requests.get('https://zenodo.org/records/25111993/files/tic93124397_repro_v1.0.0.zip?download=1',timeout=120).content
zipfile.ZipFile(io.BytesIO(b)).extractall(H+'/bundle')
subprocess.run(['gcc','-O3','-march=native','-fopenmp','-shared','-fPIC',H+'/bundle/code/mcmc_photodyn_v2.c','-lm','-o',H+'/lib.so'],check=True)
if not os.path.exists(H+'/asas3.csv'):
    r=requests.get('http://www.astrouw.edu.pl/cgi-asas/asas_cgi_get_data?053946-2103.3,asas3',timeout=60).text;ds=0;o=[]
    for l in r.splitlines():
        if l.startswith('#dataset'):ds=int(l.split('=')[1].split(';')[0])
        if l.startswith('#') or not l.strip():continue
        q=l.split();o.append([float(q[0])+2450000]+[float(x) for x in q[1:11]]+[q[11],ds])
    pd.DataFrame(o,columns=['hjd']+[f'm{i}' for i in range(5)]+[f'e{i}' for i in range(5)]+['g','ds']).to_csv(H+'/asas3.csv',index=False)
if not os.path.exists(H+'/asassn.csv'):
    B='https://asassn-v3.ifa.hawaii.edu/v3/stars/';s=requests.get(B+'gaia/dr3/2965219449495795840',timeout=60).json()['matches'][0]['star_id'];time.sleep(2)
    d=pd.read_csv(io.StringIO(requests.get(B+f'{s}/lc?format=csv',timeout=60).text),comment='#')
    d[d.quality==0][['bjd','mag','mag_err','quality','detected','camera','field','band']].to_csv(H+'/asassn.csv',index=False)
if not os.path.exists(H+'/dasch.csv'):
    q=dict(refcat='apass',ref_number=405394572210316,gsc_bin_index=54125838)
    J=requests.post('https://api.starglass.cfa.harvard.edu/public/dasch/dr7/lightcurve',json=q,timeout=90).json()
    d=pd.read_csv(io.StringIO('\n'.join(J)),low_memory=False);d[d.magcal_magdep.notna()][['date_jd','series','plate_number','limiting_mag_local','magcal_magdep','magcal_local_rms','time_accuracy_days','aflags']].to_csv(H+'/dasch.csv',index=False)
