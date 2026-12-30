import requests,re,numpy as np,pandas as pd,time,sys
from astropy.time import Time; from astropy.coordinates import Angle; import astropy.units as u
def line(tag,mjd_tai,ra,dec,mag):
    T=Time(mjd_tai,format='mjd',scale='tai').utc; dt=T.datetime; df=dt.day+(T.mjd%1); h=Angle(ra*u.deg).hms; g=Angle(abs(dec)*u.deg).dms
    return f"     {tag:7s}  C{dt.year} {dt.month:02d} {df:09.6f}{int(h.h):02d} {int(h.m):02d} {h.s:06.3f}{'-' if dec<0 else '+'}{int(g.d):02d} {int(g.m):02d} {g.s:05.2f}         {mag:4.1f} r      X05"
def batch(rows,rad=40):
    # the checker loads its orbits for the date of the FIRST line: mixed dates silently miss known objects
    assert rows.t.max()-rows.t.min()<3, 'one date per request'
    txt='\n'.join(line(f'T{i:05d}',r.t,r.ra,r.dec,r.mag) for i,r in rows.iterrows())
    p=dict(year=2026,month=12,day='1.0',which='obs',ra='',decl='',TextArea=txt,radius=rad,limit=26.0,oc='500',sort='d',mot='h',tmot='s',pdes='u',needed='f',ps='n',type='p')
    x=requests.post('https://cgi.minorplanetcenter.net/cgi-bin/mpcheck.cgi',data=p,timeout=110).text; return re.sub('<[^>]*>','',x)
def parse(x):
    out={};cur=None
    for l in x.splitlines():
        m=re.search(r'T(\d{5})',l)
        if m: cur=int(m[1]); out.setdefault(cur,[])
        k=re.search(r'^(.{24}).*?(\d+\.\d)([EW])\s+(\d+\.\d)([NS])\s+(\d+)([+-])\s+(\d+)([+-])',l)
        if k and cur is not None: out[cur].append((k[1].strip(),float(k[2])*(1 if k[3]=='E' else -1),float(k[4])*(1 if k[5]=='N' else -1),int(k[6])*(1 if k[7]=='+' else -1),int(k[8])*(1 if k[9]=='+' else -1)))
    return out
if __name__=='__main__':
    f=pd.read_pickle('fast.pkl'); s=f.loc[[0,3,107,122,145]]; t=time.time(); x=batch(s); open('mpc_t.txt','w').write(x); o=parse(x); print(time.time()-t,{k:len(v) for k,v in o.items()}); print(x[:700])
    for i,r in s.iterrows(): print(i,f.known[i],r.night,round(r.vx*150),round(r.vy*150),[a for a in o.get(i,[]) if np.hypot(a[3]-r.vx*150,a[4]-r.vy*150)<.3*r.rate*150])
