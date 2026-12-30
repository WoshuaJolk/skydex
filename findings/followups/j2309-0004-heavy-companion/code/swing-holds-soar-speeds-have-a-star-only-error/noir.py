import requests,json,sys
u='https://astroarchive.noirlab.edu/api/adv_search/find/?limit=500'
q={"outfields":["md5sum","archive_filename","original_filename","instrument","telescope","proc_type","obs_type","caldat","dateobs_min","exposure","proposal","ra_center","dec_center","filesize"],
"search":[["ra_center",347.27,347.33],["dec_center",-0.11,-0.04],["instrument","goodman","goodman spectrograph","gmos-s","cosmos","kosmos","osmos","triplespec","arcoiris","sami","mosaic_1_1","ghts_blue","ghts_red"]]}
r=requests.post(u,json=q,timeout=50); print(r.status_code,r.text[:300] if r.status_code!=200 else '')
if r.status_code!=200:
    q['search']=q['search'][:2]; r=requests.post(u,json=q,timeout=50); print(r.status_code)
d=r.json(); 
for x in d[1:]:
    if x['instrument'] not in('decam',): print(x['instrument'],x['obs_type'],x['proc_type'],x['dateobs_min'],x['exposure'],x['proposal'],x['filesize'],x['original_filename'].split('/')[-1],x['md5sum'])
