"""Clock stars: other eclipsing binaries with sharp eclipses and steady periods. Finds the Gaia id, fetches Gaia DR4 brightness and the 2-minute TESS data."""
import requests,json,csv,os,subprocess
from concurrent.futures import ThreadPoolExecutor
S={'AADor':(82.91817,-69.88388),'EC10246':(156.73425,-27.38283),'NYVir':(204.70061,-2.03036),'HWVir':(191.08430,-8.67135),'NSVS1425':(305.00194,4.63236),'HS0705':(107.67829,66.92838),'RRCae':(65.27750,-48.65083),'HS2231':(338.5404,24.6904)}
def mast(s,p):return requests.post('https://mast.stsci.edu/api/v0/invoke',data={'request':json.dumps({'service':s,'params':p,'format':'json','pagesize':2000,'page':1})},timeout=25).json()
def dl(a):
    u,p=a
    if not(os.path.exists(p) and os.path.getsize(p)>5000):open(p,'wb').write(requests.get(u,timeout=90).content)
    return os.path.getsize(p)
def star(n):
    ra,de=S[n]
    for k in range(3):
        try:
            c=mast('Mast.Catalogs.Tic.Cone',{'ra':ra,'dec':de,'radius':.004})['data'];i=str(min(c,key=lambda x:x['Tmag'])['ID'])
            r=mast('Mast.Caom.Filtered',{'columns':'obs_id,t_exptime,sequence_number,provenance_name,dataURL,target_name','filters':[{'paramName':'target_name','values':[i]},{'paramName':'obs_collection','values':['TESS']}]})['data'];break
        except Exception as e:r=[];print(n,str(e)[:80])
    r=[x for x in r if str(x['dataURL']).endswith('-s_lc.fits')];r.sort(key=lambda x:x['sequence_number']);u=[(x['sequence_number'],x['dataURL'],x['target_name']) for x in r];return n,u
if __name__=='__main__':
    os.makedirs('ctl',exist_ok=True)
    with ThreadPoolExecutor(8) as t:L=list(t.map(star,S))
    for n,u in L:print(n,u[0][2] if u else None,[x[0] for x in u])
    def gid(n):
        f=f'ctl/{n}_id.csv';subprocess.run(['python','tap.py',f,"SELECT source_id,phot_g_mean_mag,ra,dec FROM gaiadr4.gaia_source WHERE 1=CONTAINS(POINT('ICRS',ra,dec),CIRCLE('ICRS',%f,%f,0.004)) AND phot_g_mean_mag<16.5"%S[n]],capture_output=True);return n,[(r['source_id'],r['phot_g_mean_mag']) for r in csv.DictReader(open(f))]
    with ThreadPoolExecutor(4) as t:G=dict(t.map(gid,S))
    print(G);json.dump([L,G],open('ctl/list.json','w'))
    J=[]
    for n,u in L:
        if u and G[n]:
            k=u if len(u)<=6 else [u[int(i*(len(u)-1)/5)] for i in range(6)]
            J+=[('https://mast.stsci.edu/api/v0.1/Download/file?uri='+x[1],f'ctl/{n}_{x[0]}.fits') for x in k];J.append(('https://gea.esac.esa.int/data-server/data?FORMAT=csv&RELEASE=Gaia+DR4&DATA_STRUCTURE=DATAMODEL_STANDARD&RETRIEVAL_TYPE=EPOCH_PHOTOMETRY&ID=Gaia+DR4+'+min(G[n],key=lambda z:float(z[1]))[0],f'ctl/{n}_g.csv'))
    with ThreadPoolExecutor(10) as t:print(sum(x>5000 for x in t.map(dl,J)),'files of',len(J))
