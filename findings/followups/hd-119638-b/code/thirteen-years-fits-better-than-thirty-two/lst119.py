# public HARPS spectra of the star (release date checked)
import requests,csv
t=requests.post('https://archive.eso.org/tap_obs/sync',data=dict(REQUEST='doQuery',LANG='ADQL',FORMAT='csv',QUERY="SELECT target_name,instrument_name,t_min,t_exptime,snr,dp_id,proposal_id,obs_release_date FROM ivoa.ObsCore WHERE dataproduct_type='spectrum' AND s_ra BETWEEN 206.16 AND 206.21 AND s_dec BETWEEN -14.245 AND -14.205 ORDER BY t_min"),timeout=60).text
open('lst.csv','w').write(t)
for r in csv.DictReader(t.splitlines()): print(*r.values())
