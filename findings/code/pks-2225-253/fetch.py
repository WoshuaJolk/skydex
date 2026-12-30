import requests,concurrent.futures as cf
def tap(t,q):
 r=requests.get('https://casda.csiro.au/casda_vo_tools/tap/sync',params=dict(REQUEST='doQuery',LANG='ADQL',FORMAT='csv',QUERY=q),timeout=40)
 open(t,'w').write(r.text)
 print(t,len(r.content),r.text[:100])
def go(t):
 if t=='nvss':
  r=requests.get('https://vizier.cfa.harvard.edu/viz-bin/asu-tsv',params={'-source':'VIII/65','-c':'337.1294 -25.13185','-c.rm':'65','-out.add':'_r,_RAJ2000,_DEJ2000','-out.max':10000},timeout=30);open(t,'w').write(r.text);print(t,len(r.content))
 elif t=='tables':tap(t,"select table_name from tap_schema.tables where table_name like '%racs_mid%'")
 else:tap(t,'select top 4000 * from AS110.racs_mid_components_v01 where 1=contains(point(\'ICRS\',ra,dec),circle(\'ICRS\',337.1294,-25.13185,1.08))')
if __name__=='__main__':list(cf.ThreadPoolExecutor(3).map(go,['tables','racs','nvss']))
