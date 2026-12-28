# how fast must two pieces separate, at different dates since 1739, to arrive 38 days apart?
from strip import *
f=np.load('fit_X2_1.npz'); E0=float(f['E0']); s=f['s']; Tq=E0+120
def tp_after(s,t):   # next perihelion near 2027 from a state at t, full gravity, dust-code integrator
    S=goto(s,t,np.zeros(3),Tq-150)[0]; y=S-sun(Tq-150); e,q,w,om,i=osc(S,Tq-150); r=np.linalg.norm(y[:3]); a=q*AU/(1-e); E=2*np.pi-np.arccos((1-r/a)/e); return Tq-150+(2*np.pi-(E-e*np.sin(E)))*np.sqrt(a**3/GMS)
print('split date | distance au | days of arrival shift per 1 m/s (along track, outward, sideways) | speed for 38.4 days')
for d in ((1739,6,18),(1739,8,1),(1740,1,1),(1741,1,1),(1745,1,1),(1760,1,1),(1800,1,1),(1883,1,1),(1950,1,1),(1990,1,1),(2010,1,1),(2020,1,1),(2024,1,1),(2025,6,1),(2026,3,1)):
    t=jd(*d); b=back(s,E0,t); t0=tp_after(b,t); y=b-sun(t); vh=y[3:]/np.linalg.norm(y[3:]); rh=y[:3]/np.linalg.norm(y[:3]); nh=np.cross(rh,vh); nh/=np.linalg.norm(nh); g=[]
    for u_ in (vh,rh,nh):
        z=b.copy(); z[3:]+=u_*.05*86.4; g.append((tp_after(z,t)-t0)*20)   # 0.05 m/s = 4.32 km/day
    m=np.linalg.norm(g); print('%d-%02d  %.1f au  %+.1f %+.1f %+.1f  -> %.3f m/s  (check: arrival %s)'%(d[0],d[1],np.linalg.norm(y[:3])/AU,*g,38.4/m,cal(t0)[:10]))
