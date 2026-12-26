import urllib.request,urllib.parse,concurrent.futures,pathlib,hashlib
base='https://vizier.cfa.harvard.edu/viz-bin/asu-tsv'
coords={'centroid':'33.1990 -31.9626','host':'33.15396537650555 -31.944630212617'}
cats={'DES-LSB':'J/ApJS/252/18','SMUDGes-II':'J/ApJS/257/60','SMUDGes-III':'J/ApJS/261/11','SMUDGes-IV':'J/ApJS/267/27','APM':'J/MNRAS/278/1025/galaxy','2MASX':'VII/233/xsc','ARP':'VII/170/catalog','ESO':'VII/34C/catalog','RC3':'VII/155/rc3'}
tasks=[]
for k,c in cats.items():
 p={'-source':c,'-c':coords['centroid'],'-c.rs':'120','-out.all':'1','-out.max':'100'};tasks.append((k+'-centroid.tsv',base+'?'+urllib.parse.urlencode(p)))
p={'-source':'J/ApJS/199/26/table3','-c':coords['host'],'-c.rs':'120','-out.all':'1','-out.max':'100'};tasks.append(('2mrs-host.tsv',base+'?'+urllib.parse.urlencode(p)))
# UK Schmidt plate direct STScI archive
p={'v':'poss2ukstu_red','r':'33.15396537650555','d':'-31.944630212617','e':'J2000','h':'8.3','w':'8.3','f':'fits','c':'none'}
tasks.append(('DSS2-Red.fits','https://archive.stsci.edu/cgi-bin/dss_search?'+urllib.parse.urlencode(p)))
# official exposure list 
tasks.append(('DR10-exposures.html','https://www.legacysurvey.org/viewer/data-for-radec/?ra=33.15396537650555&dec=-31.944630212617&layer=ls-dr10'))
def fetch(t):
 n,u=t
 try:
  with urllib.request.urlopen(u,timeout=30) as r:d=r.read();s=r.status
  pathlib.Path(n).write_bytes(d)
  return (n,s,len(d),hashlib.sha256(d).hexdigest(),u)
 except Exception as e:return (n,str(e),0,'',u)
with concurrent.futures.ThreadPoolExecutor(max_workers=3) as ex:
 for ans in ex.map(fetch,tasks):
  print(*ans,sep='\t',flush=True)
