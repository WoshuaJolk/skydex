# public HARPS spectra of the star (release date checked)
import requests,csv
t=requests.post('https://archive.eso.org/tap_obs/sync',data=dict(REQUEST='doQuery',LANG='ADQL',FORMAT='csv',QUERY="SELECT target_name,instrument_name,t_min,t_exptime,snr,dp_id,proposal_id,obs_release_date FROM ivoa.ObsCore WHERE dataproduct_type='spectrum' AND s_ra BETWEEN 126.52 AND 126.58 AND s_dec BETWEEN -5.775 AND -5.73 ORDER BY t_min"),timeout=60).text
open('lst.csv','w').write(t)
for r in csv.DictReader(t.splitlines()): print(*r.values())
