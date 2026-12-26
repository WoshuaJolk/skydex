"""Small keep-alive byte-range reader for the public bucket; at most 4 connections (one per thread)."""
import http.client, threading, time
H='nasa-irsa-spherex.s3.us-east-1.amazonaws.com'; _t=threading.local(); BYTES=[0]
def rng(key,a,b):
    """bytes a..b-1 of an object"""
    for k in range(5):
        try:
            if getattr(_t,'c',None) is None: _t.c=http.client.HTTPSConnection(H,timeout=60)
            _t.c.request('GET','/'+key,headers={'User-Agent':'generic-astro-client/1.0','Range':f'bytes={a}-{b-1}'})
            r=_t.c.getresponse(); d=r.read()
            if r.status in (200,206): BYTES[0]+=len(d); return d
            if r.status in (403,404,416): return None
        except Exception: pass
        try: _t.c.close()
        except Exception: pass
        _t.c=None; time.sleep(2*3**k)
    raise IOError(key)
