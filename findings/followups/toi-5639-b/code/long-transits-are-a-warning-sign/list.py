import requests,json
r={'service':'Mast.Caom.Filtered','format':'json','pagesize':2000,'params':{'columns':'obs_id,provenance_name,sequence_number,dataURL,t_exptime,t_min','filters':[{'paramName':'target_name','values':['166054851']},{'paramName':'dataproduct_type','values':['timeseries']}]}}
json.dump({'TOI-5639.01':requests.post('https://mast.stsci.edu/api/v0/invoke',data={'request':json.dumps(r)},timeout=60).json()['data']},open('obs.json','w'))
