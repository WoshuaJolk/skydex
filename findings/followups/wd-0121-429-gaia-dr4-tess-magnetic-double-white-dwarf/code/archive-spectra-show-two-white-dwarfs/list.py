"""Lists the raw frames: list.txt (SOAR, NOIRLab archive) and allsci.txt, arcs.txt (VLT/FORS2, ESO archive)."""
import requests
q={"outfields":["md5sum","original_filename","instrument","dateobs_min"],"search":[["ra_center",20.95,21.09],["dec_center",-42.75,-42.61]]}
d=requests.post('https://astroarchive.noirlab.edu/api/adv_search/find/?limit=1000',json=q,timeout=60).json()[1:]
with open('list.txt','w') as h:
    for x in d:
        n=x['original_filename'].split('/')[-1]
        if x['instrument']=='goodman' and 'LHS1243' in n and ('R_1200' in n or '1200alpha' in n): h.write(n+' '+x['md5sum']+'\n')
def eso(s): return requests.get('https://archive.eso.org/tap_obs/sync',params=dict(REQUEST='doQuery',LANG='ADQL',FORMAT='csv',QUERY=s),timeout=60).text.split()[1:]
open('allsci.txt','w').write('\n'.join(eso("SELECT dp_id FROM dbo.raw WHERE instrument='FORS2' AND ra BETWEEN 21.0 AND 21.05 AND dec BETWEEN -42.70 AND -42.66 AND dp_cat='SCIENCE' AND exposure>60"))+'\n')
open('arcs.txt','w').write('FORS2.2024-10-08T09:41:32.432\nFORS2.2024-10-08T09:41:32.433\n')
