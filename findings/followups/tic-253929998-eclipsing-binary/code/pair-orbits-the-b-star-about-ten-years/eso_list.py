# public reduced spectra at the star's place
import requests,sys
ra,de=float(sys.argv[1]),float(sys.argv[2])
print(requests.post('https://archive.eso.org/tap_obs/sync',data=dict(REQUEST='doQuery',LANG='ADQL',FORMAT='csv',QUERY=f"SELECT target_name,instrument_name,t_min,t_exptime,em_min,em_max,em_res_power,snr,dp_id,proposal_id FROM ivoa.ObsCore WHERE dataproduct_type='spectrum' AND s_ra BETWEEN {ra-.002} AND {ra+.002} AND s_dec BETWEEN {de-.0015} AND {de+.0015} ORDER BY t_min"),timeout=60).text)
