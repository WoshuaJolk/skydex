"""Expected moonlight during the two lunar eclipses, relative to the uneclipsed Moon -> expected.csv
Each point of the Moon sees the Sun past the Earth. For every ring of tangent height h: refraction bends the ray, the ring transmits exp(-tau),
and the part of the limb-darkened Sun behind it is added up (brightness is conserved along a ray). Then an average over the lunar disc and the exposure.
Atmosphere: standard density profile, Rayleigh scattering, thin background aerosol, 300 Dobson units of ozone centred at 22 km (sd 5 km), opaque below 8 km (cloud).
usage: uv run --with numpy,astropy python model.py"""
import csv, os, numpy as np, astropy.units as u
from astropy.time import Time
from astropy.coordinates import get_body
H0 = os.path.dirname(os.path.abspath(__file__)) + '/'
R = 6371.; LAM = np.array([500., 600., 750.])                      # km, nm
O3 = np.array([1.177e-21, 5.021e-21, 3.968e-22])                   # cm2, 223 K, 10 nm means of Serdyuchenko et al. 2014
RAY = np.array([.1430, .0677, .0273])                              # vertical Rayleigh depth
LD = np.array([.66, .56, .44])                                     # linear limb darkening of the Sun
VEQ = 14.05*np.pi/180/86400*695700.                                # km/s at one solar radius, mean of the rotation over the disc
POLE = np.array([np.cos(np.radians(63.87))*np.cos(np.radians(286.13)), np.cos(np.radians(63.87))*np.sin(np.radians(286.13)), np.sin(np.radians(63.87))])
zt = [0, 5, 10, 15, 20, 25, 30, 40, 50, 60, 100]; dt = np.log([1, .601, .3376, .159, .07258, .03272, .01503, .00326, .000838, .000253, 4.6e-7])
h = np.arange(.05, 100, .1)

def atmosphere(o3=300., cloud=8.):
    n = np.exp(np.interp(h, zt, dt)); H = np.where(h < 11, 8.8, 6.6)
    bend = 2.77e-4*n*np.sqrt(2*np.pi*R/H); tau = (n*np.sqrt(2*np.pi*R*H)/8.43)[:, None]*RAY
    z = np.arange(0, 80.05, .1); layer = np.exp(-.5*((z-22)/5)**2); layer /= layer.sum()*.1
    s = np.arange(0, 1200, 2.); Z = np.sqrt((R+h[:, None])**2+s**2)-R
    tau = tau + (2*np.interp(Z, z, layer, right=0).sum(1)*2.)[:, None]*o3*2.687e16*O3
    tau = tau + (2e-4*350*np.exp(-np.clip(h-18, 0, None)/4))[:, None]*(LAM/550)**-1.3
    t = np.exp(-tau); t[h < cloud] = 0
    return bend, t

def table(Dm, Ds, atm):
    """flux and mean solar offset (solar radii, along Earth centre -> Sun centre) against the angle Earth centre - Sun centre"""
    bend, t = atm; s = 695700/Ds; ph = (np.arange(360)+.5)/360*np.pi; d = np.arange(0, .032, .0002)
    ho = np.concatenate([np.arange(100.5, 400, 1), np.arange(402.5, 14000, 5)]); w = np.concatenate([np.full(300, 1.), np.full(len(ho)-300, 5.)])
    th = np.concatenate([(R+h)/Dm-bend, (R+ho)/Dm]); sa = np.concatenate([(R+h)*.1, (R+ho)*w])/Dm**2; tt = np.vstack([t, np.ones((len(ho), 3))])
    F = np.zeros((len(d), 3)); X = np.zeros((len(d), 3))
    for i, a in enumerate(d):
        x = th[:, None]*np.cos(ph)-a; r2 = (x**2+(th[:, None]*np.sin(ph))**2)/s**2; k = r2 < 1; mu = np.sqrt(np.where(k, 1-r2, 0))
        for j in range(3):
            I = k*(1-LD[j]*(1-mu)); F[i, j] = (I.sum(1)*sa*tt[:, j]).sum(); X[i, j] = ((I*x/s).sum(1)*sa*tt[:, j]).sum()
    n = F[-5:].mean(0)
    return d, F/n, X/n

m = 41; g = (np.arange(m)+.5)/m*2-1; gx, gy = np.meshgrid(g, g); k = gx**2+gy**2 < 1; PX, PY = gx[k]*1737.4, gy[k]*1737.4
def moon(mjd, tab):
    d, F, X = tab; t = Time(mjd, format='mjd'); a = get_body('moon', t).cartesian.xyz.to_value(u.km); s = get_body('sun', t).cartesian.xyz.to_value(u.km)
    e = np.cross([0, 0, 1], a); e /= np.linalg.norm(e); q = np.cross(a, e); q /= np.linalg.norm(q); P = a+PX[:, None]*e+PY[:, None]*q
    A = -P/np.linalg.norm(P, axis=1)[:, None]; S = s-P; S /= np.linalg.norm(S, axis=1)[:, None]; c = np.arccos((A*S).sum(1))
    uu = S-(A*S).sum(1)[:, None]*A; uu /= np.linalg.norm(uu, axis=1)[:, None]; v = VEQ*(np.cross(POLE[None], uu)*S).sum(1)
    f = np.array([np.interp(c, d, F[:, j]).mean() for j in range(3)]); x = np.interp(c, d, X[:, 1])
    return f, (x*v).mean()/f[1]
dip = lambda f: 1-f[1]/np.exp(.6*np.log(f[0])+.4*np.log(f[2]))

if __name__ == '__main__':
    out = []
    for night in ('20211118', '20220515'):
        E = [r for r in csv.DictReader(open(H0+'exposures.csv')) if r['night'] == night]
        t = Time(float(E[len(E)//2]['mjd_start']), format='mjd'); Dm = get_body('moon', t).distance.km; Ds = get_body('sun', t).distance.km+Dm
        T = {nm: table(Dm, Ds, atmosphere(**kw)) for nm, kw in (('std', {}), ('none', dict(o3=0.)), ('low', dict(cloud=5.)), ('high', dict(cloud=12.)))}
        for r in E:
            ts = float(r['mjd_start'])+float(r['exptime_s'])/86400*(np.arange(5)+.5)/5; q = {nm: [moon(x, tab) for x in ts] for nm, tab in T.items()}
            f = {nm: np.mean([x[0] for x in v], 0) for nm, v in q.items()}; v = np.average([x[1] for x in q['std']], weights=[x[0][1] for x in q['std']])
            out.append([night, r['expid'], '%.5f' % f['std'][1]]+['%.4f' % dip(f[nm]) for nm in ('std', 'none', 'low', 'high')]+['%.3f' % v]); print(*out[-1], flush=True)
    with open(H0+'expected.csv', 'w') as o:
        o.write('night,expid,light_left_600nm,dip,dip_no_ozone,dip_cloud_5km,dip_cloud_12km,line_shift_km_s\n'+'\n'.join(','.join(x) for x in out)+'\n')
