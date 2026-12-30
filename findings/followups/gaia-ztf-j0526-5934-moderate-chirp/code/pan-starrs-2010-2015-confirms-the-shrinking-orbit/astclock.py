"""Time scale of Pan-STARRS obsTime from asteroids: the observatory (code F51) reported them to the Minor Planet Center in UTC; the same detections in the DR2 table give obsTime"""
import requests,csv,io,numpy as np
from concurrent.futures import ThreadPoolExecutor
A=[5000,7000,9000,12000,15000,20000,25000,30000,35000,40000,45000,50000,60000,70000]
def obs(n):
    try:s=requests.get('https://data.minorplanetcenter.net/api/get-obs',json={'desigs':[str(n)],'output_format':['OBS80']},timeout=40).json()[0]['OBS80']
    except Exception as e:print(n,str(e)[:90]);return []
    o=[]
    for l in s.split('\n'):
        if l[77:80]!='F51':continue
        y,m,d=l[15:32].split();y=int(y)
        if y>2014:continue
        from datetime import date
        mjd=(date(y,int(m),1)-date(1858,11,17)).days+float(d)-1;h=[float(x) for x in l[32:44].split()];g=l[44:56];q=[float(x) for x in g[1:].split()];o.append((n,mjd,15*(h[0]+h[1]/60+h[2]/3600),(-1 if g[0]=='-' else 1)*(q[0]+q[1]/60+q[2]/3600),len(d.split('.')[1])))
    return o
def match(a):
    n,mjd,ra,de,nd=a
    try:t=requests.get(f'https://catalogs.mast.stsci.edu/api/v0.1/panstarrs/dr2/detection.csv?ra={ra:.6f}&dec={de:.6f}&radius=0.0004&pagesize=500&columns=[obsTime,expTime,ra,dec,filterID]',timeout=60).text
    except Exception:return None
    for r in csv.DictReader(io.StringIO(t)):
        try:x=(float(r['obsTime'])-mjd)*86400
        except (ValueError,KeyError,TypeError):continue
        if abs(x)<120:return n,mjd,x,float(r['expTime']),3600*np.hypot((float(r['ra'])-ra)*np.cos(np.radians(de)),float(r['dec'])-de),nd
if __name__=='__main__':
    with ThreadPoolExecutor(6) as t:O=sum(t.map(obs,A),[])
    print(len(O),'F51 observations before 2015');g=np.random.default_rng(1);O=[O[i] for i in g.permutation(len(O))[:90]]
    with ThreadPoolExecutor(8) as t:M=[m for m in t.map(match,O) if m]
    for m in sorted(M,key=lambda x:x[1]):print('asteroid %d MJD(UTC) %.5f obsTime minus UTC %.1f s, exposure %.0f s, distance %.2f arcsec, decimals %d'%m)
    if M:print('median',np.median([m[2] for m in M]),len(M))
