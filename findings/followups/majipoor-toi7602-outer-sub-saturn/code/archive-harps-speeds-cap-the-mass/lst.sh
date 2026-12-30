#!/bin/bash
# list of the public reduced spectra -> sp.csv
curl -s -G https://archive.eso.org/tap_obs/sync --data-urlencode REQUEST=doQuery --data-urlencode LANG=ADQL --data-urlencode FORMAT=csv --data-urlencode "QUERY=SELECT instrument_name,dp_id,t_min,snr,t_exptime,obs_release_date,target_name,proposal_id FROM ivoa.ObsCore WHERE dataproduct_type='spectrum' AND INTERSECTS(s_region,CIRCLE('',103.1063,-39.6875,0.01))=1 ORDER BY t_min" > sp.csv
