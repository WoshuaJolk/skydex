from orb import *; from astropy.time import Time
o=pd.read_pickle('final19.pkl').reset_index(drop=True); r=o[o.obj==157].iloc[0]; G=grid(r.t0-2,r.t0+22); L=[]
for day in ('2026-12-29','2026-12-30','2026-12-31','2027-01-02','2027-01-04','2027-01-07','2027-01-10'):
    t=Time(day+' 06:00',scale='utc').tai.mjd; O=obs(np.array([t]))[0]
    def rd(y): q=prop(y,r.t0,np.array([t+32.184/86400-.0011]),G)[0]-O; d=np.linalg.norm(q); return np.degrees(np.arctan2(q[1],q[0]))%360,np.degrees(np.arcsin(q[2]/d)),d,np.linalg.norm(q+O)
    a=rd(r.y); P=np.array([rd(y) for y in r.Y[:120]]); c=np.cos(np.radians(a[1])); ph=np.degrees(np.arccos((a[2]**2+a[3]**2-np.linalg.norm(O)**2)/(2*a[2]*a[3]))); T=np.tan(np.radians(ph/2)); V=r.H+5*np.log10(a[2]*a[3])-2.5*np.log10(.85*np.exp(-3.33*T**.63)+.15*np.exp(-1.87*T**1.22)); L.append((day,round(a[0],3),round(a[1],3),round((P[:,0]*c).std()*2*60,1),round(P[:,1].std()*2*60,1),round(a[2],4),round(a[2]*149.6,1),round(V,1)))
e=pd.DataFrame(L,columns='date_06UT ra dec err_ra_arcmin err_dec_arcmin dist_au dist_Mkm mag'.split()); print(e.to_string(index=False)); e.to_csv('eph157.csv',index=False)
