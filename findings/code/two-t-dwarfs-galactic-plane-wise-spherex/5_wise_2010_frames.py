import urllib.request as U,re,numpy as np,concurrent.futures as cf,json
from astropy.coordinates import SkyCoord
B='https://nasa-irsa-wise.s3.us-west-2.amazonaws.com/'
def ls(p):
    out=[];tok=''
    while 1:
        t=U.urlopen(B+f'?list-type=2&delimiter=/&prefix={p}'+(f'&continuation-token={U.quote(tok)}' if tok else ''),timeout=60).read().decode()
        out+=re.findall('<Prefix>([^<]+)</Prefix></CommonPrefixes>',t)
        m=re.search('<NextContinuationToken>([^<]+)',t)
        if not m:return out
        tok=m[1]
R='wise/allsky/images/4band_p1bm_frm/'
def hdr(s,f):
    u=f'{B}{R}{s[-2:]}/{s}/{f:03d}/{s}{f:03d}-w2-int-1b.fits'
    try:
        h=U.urlopen(U.Request(u,headers={'Range':'bytes=0-28799'}),timeout=60).read().decode('latin1')
        g=lambda k:float(re.search(k+r'\s*=\s*([-\d.E+]+)',h)[1])
        return g('CRVAL1'),g('CRVAL2'),g('MJD_OBS'),u
    except Exception as e: return None
if __name__=='__main__':
    sc=sorted(x.split('/')[-2] for g in ls(R) for x in ls(g))
    print(len(sc),sc[0],sc[-1])
    ex=cf.ThreadPoolExecutor(40)
    res={}
    H=dict(zip(sc,ex.map(lambda s:next((h for h in (hdr(s,f) for f in(100,60,140)) if h),None),sc)))
    H={k:v for k,v in H.items() if v}
    json.dump(H,open('work/H.json','w')); print(len(H))
