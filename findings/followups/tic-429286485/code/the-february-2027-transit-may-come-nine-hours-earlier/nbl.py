# neighbours in sector 36, camera 1, CCD 1 with TESS-SPOC light curves
import requests,json
def m(service,params,**k): return requests.post('https://mast.stsci.edu/api/v0/invoke',data=dict(request=json.dumps(dict(service=service,params=params,format='json',**k))),timeout=90).json()['data']
S=m('Mast.Catalogs.Filtered.Tic.Position',dict(columns='ID,Tmag,ra,dec',filters=[dict(paramName='Tmag',values=[dict(min=9.,max=11.8)])],ra=167.641071,dec=-23.202463,radius=1.6),pagesize=400,page=1); ids=[str(s['ID']) for s in S if str(s['ID'])!='429286485']; print(len(ids),'stars')
D=m('Mast.Caom.Filtered',dict(columns='obs_id,provenance_name,sequence_number,dataURL,target_name',filters=[dict(paramName='target_name',values=ids),dict(paramName='provenance_name',values=['TESS-SPOC']),dict(paramName='sequence_number',values=[36])]),pagesize=2000,page=1)
u=[d['dataURL'] for d in D if '-s0036' in d['dataURL']]; print(len(u),'light curves',sorted({x.split('/')[-1] for x in u})[:2]); open('nb.txt','w').write('\n'.join(u[:150])+'\n')
