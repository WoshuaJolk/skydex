"""How many novae should two such Decembers show? Run: uv run --with numpy,astropy python expected.py galnovae.txt   (list of Galactic novae by Bill Gray, github.com/Bill-Gray/galnovae)
The novae of 2006-2025 erupt again on a random day; seen if brighter than 10.0 on 2+ of the days on which CCOR has the place (within 5 deg of the ecliptic, within 5 deg of the Sun in longitude), t2 = 5, 15, 40 days"""
import re,sys,numpy as np; from astropy.coordinates import SkyCoord,get_sun; from astropy.time import Time
R=[]
for l in open(sys.argv[1]):
    y=l[14:18]
    if not y.isdigit() or not 2006<=int(y)<=2025: continue
    try: r=[float(x) for x in l[43:54].split()]; d=[abs(float(x)) for x in l[58:69].split()]; s=-1 if '-' in l[58:61] else 1; m=min(float(x) for x in re.findall(r'\d+\.?\d*',l[71:90]))
    except ValueError: continue
    if len(r)==3 and len(d)==3: R.append((15*(r[0]+r[1]/60+r[2]/3600),s*(d[0]+d[1]/60+d[2]/3600),m))
R=np.array(R); e=SkyCoord(R[:,0],R[:,1],unit='deg').transform_to('barycentricmeanecliptic'); lo,la,m=e.lon.deg,e.lat.deg,R[:,2]; k=(abs(la)<5)&(lo>244)&(lo<283); print('novae 2006-2025',len(R),'in the strip',k.sum(),'of these peak <10:',(k&(m<10)).sum(),'<9:',(k&(m<9)).sum())
t=np.arange(61375,61406); s=get_sun(Time(t,format='mjd')); sl=SkyCoord(s.ra,s.dec).transform_to('barycentricmeanecliptic').lon.deg; tot=0
for a,b,p in zip(lo[k],la[k],m[k]):
    dd=t[(np.hypot(sl-a,b)>1.2)&(abs(sl-a)<5)]
    for t2 in (5,15,40):
        ts=np.arange(61000,61410)[:,None]; dt=dd[None]-ts; mm=np.where(dt<0,99,p+2*dt/t2); tot+=((mm<10).sum(1)>=2).sum()/365.25/3/20
print('expected per December %.3f, two Decembers %.3f'%(tot,2*tot))
