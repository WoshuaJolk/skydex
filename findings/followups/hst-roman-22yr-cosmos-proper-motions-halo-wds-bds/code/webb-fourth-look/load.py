"loads the pipeline's own source lists (_cat.ecsv) of all combined NIRCam pictures of programs 1727 and 1837 from the archive's public copy at Amazon; keeps the needed columns; one at a time"
import json,subprocess,os,time,gzip,shutil,sys
rows=[]
for p in ['1727','1837']: rows+=[x for x in json.load(open(f'data/mast-{p}.json'))['data'] if 'NIRCAM' in x['instrument_name'].upper() and x['dataRights']=='PUBLIC']
F=['F277W','F150W','F115W','F444W','F200W','F090W','F356W','F410M']; rows.sort(key=lambda x:(F.index(x['filters']),x['obs_id'])); os.makedirs('data/cat',exist_ok=True)
K=['sky_centroid.ra','sky_centroid.dec','aper_total_abmag','aper_total_abmag_err','aper50_abmag','aper50_abmag_err','CI_50_30','CI_70_30','is_extended','sharpness','nn_dist','semimajor_sigma','ellipticity']
print(len(rows),flush=True); bad=0
for i,x in enumerate(rows):
    o=x['obs_id']; f=f'data/cat/{o}.csv.gz'
    if os.path.exists(f): continue
    if shutil.disk_usage('/').free<17e9: print('disk',flush=True); break
    if os.path.exists('HOLD'): print('hold',flush=True); break
    t=o.split('_')[0]; u=f"https://stpubdata.s3.amazonaws.com/jwst/public/{t[:7]}/L3/t/{t[8:]}/{o}_cat.ecsv"
    r=subprocess.run(['curl','-sS','-m','120','-w','\n%{http_code}',u],capture_output=True).stdout; body,code=r.rsplit(b'\n',1); code=code.decode()
    if code in('403','429','503'): print('REFUSED',code,o,flush=True); break
    if code!='200': bad+=1; print('miss',code,o,flush=True); time.sleep(1); continue
    L=[l for l in body.decode().split('\n') if l and l[0]!='#']; h=L[0].split(); j=[h.index(k) for k in K]; n=0
    with gzip.open(f+'.part','wt') as g:
        g.write(','.join(K)+'\n')
        for l in L[1:]:
            v=l.split()
            if len(v)!=len(h): continue
            g.write(','.join([v[j[0]][:13],v[j[1]][:12]]+[v[a][:7] for a in j[2:]])+'\n'); n+=1
    os.rename(f+'.part',f)
    if i%20==0: print(time.strftime('%H:%M',time.gmtime()),i,o,n,flush=True)
    time.sleep(0.5)
print('end',len(os.listdir('data/cat')),'bad',bad,flush=True)
