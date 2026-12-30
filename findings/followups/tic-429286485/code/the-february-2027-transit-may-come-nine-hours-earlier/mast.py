import requests,json
q=dict(service='Mast.Caom.Filtered',format='json',params=dict(columns='obsid,obs_id,provenance_name,sequence_number,dataURL,t_exptime',filters=[dict(paramName='target_name',values=['429286485']),dict(paramName='dataproduct_type',values=['timeseries'])]))
r=requests.post('https://mast.stsci.edu/api/v0/invoke',data=dict(request=json.dumps(q)),timeout=80).json()
for d in r['data']: print(d['provenance_name'],d['sequence_number'],d['t_exptime'],d['obs_id'],d['dataURL'])
