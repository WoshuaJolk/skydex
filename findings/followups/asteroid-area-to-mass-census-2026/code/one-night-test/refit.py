"""refit.py "2016 TA56" ["2016 PC2" ...] : fit an asteroid's orbit and its non-gravitational terms, then leave out every night in turn.

This is the SECOND fitter of the page (columns fit2_* in pushes.csv). Needs (all on PyPI):
  pip install "rebound<5" assist numpy pyerfa healpy naif-de440 jpl-small-bodies-de441-n16 jpl-debias-2018 mpc-obscodes astropy-iers-data
Positions come from the Minor Planet Center's public service, one request per asteroid, kept in ./cache. Start values: start.csv (JPL elements and force law).
Model: DE440 + 16 asteroids, relativity (ASSIST); star-catalogue corrections of Eggl et al. 2020; a short version of the station errors of Veres et al. 2017;
error times sqrt(N/4) for more than 4 positions of one station and night; 1 s clock error; positions beyond 3 sigma rejected, taken back below 2.8.
"""
import sys, os, json, csv, math, time, urllib.request, numpy as np, erfa, rebound, assist, healpy as hp
import naif_de440, jpl_small_bodies_de441_n16 as SB, mpc_obscodes, jpl_debias_2018 as JD, astropy_iers_data
HERE = os.path.dirname(os.path.abspath(__file__)); CACHE = os.path.join(HERE, 'cache')
EPH = assist.Ephem(naif_de440.de440, SB.de441_n16); T0 = EPH.jd_ref; CL = 173.14463267424034; AU = 149597870.7; R2A = 206264.80624709636; GM = 0.29591220828411956e-3
OBC = json.load(open(mpc_obscodes.mpc_obscodes)); CC = JD.CATALOG_CODES; KIND = {'A1': 0, 'A2': 1, 'A3': 2}
NAME = {'UCAC4': 'q', 'UCAC2': 'r', 'UCAC3': 'u', 'USNOB1': 'o', 'USNOA2': 'c', 'USNOSA2': 'd', 'USNOA1': 'a', 'USNOSA1': 'b', 'PPMXL': 't', 'NOMAD': 'v', '2MASS': 'L', 'CMC14': 'w', 'CMC15': 'Q', 'SDSS8': 'n', 'SDSS7': 'N', 'SSTRC4': 'R', 'URAT1': 'S', 'UCAC1': 'e', 'GSC1.1': 'i', 'GSC1.2': 'j', 'GSCACT': 'm', 'PPM': 'p'}

def tables():
    f = os.path.join(CACHE, 'bias64.npy')
    if not os.path.exists(f): np.save(f, np.array([l.split() for l in open(JD.bias_dat) if l.strip() and l[0] != '!'], dtype='f4'))
    u = [(float(l[7:15]), float(l[58:68])) for l in open(astropy_iers_data.IERS_A_FILE) if l[58:68].strip()]
    return np.load(f, mmap_mode='r'), np.array(u).T

def fetch(des):
    f = os.path.join(CACHE, des.replace(' ', '_') + '.json')
    if not os.path.exists(f):
        q = json.dumps({'desigs': [des], 'output_format': ['ADES_DF']}).encode()
        r = urllib.request.Request('https://data.minorplanetcenter.net/api/get-obs', data=q, method='GET', headers={'Content-Type': 'application/json', 'User-Agent': 'generic-astro-client/1.0'})
        b = json.loads(urllib.request.urlopen(r, timeout=180).read())[0]; json.dump(b, open(f, 'w')); time.sleep(1.5)
    return json.load(open(f))['ADES_DF']

def error(o, mjd):
    """error of one position in arcsec, before the sqrt(N/4) rule"""
    s = o['stn']; m = o['mode'] or ''; gaia = (o.get('astcat') or '').startswith('Gaia')
    if m in ('PHO', 'PHA', 'NOR', 'UNK', ''): return 10. if mjd < 11368 else 5. if mjd < 33282 else 2.5
    if m in ('OCC', 'MIC', 'TDI'): return {'OCC': .05, 'MIC': 2., 'TDI': 1.5}[m]
    if s == '568' and gaia: return .15
    if s in ('T09', 'T12', 'T14') and mjd > 59858: return .3
    t = {'F51': .2, 'F52': .2, 'G96': .5, '703': 1. if mjd < 56658 else .8, 'E12': .75, '704': 1., '691': .6 if mjd < 56240 else .5, '291': .6 if mjd < 56240 else .5, '644': .6 if mjd < 52883 else .4,
         '699': .8, 'G45': .6, '608': .6, '645': .3, '689': .5, '568': .5, 'T09': .1, 'T12': .1, 'T14': .1, 'H01': .3, 'W84': .5, 'I52': .5, 'V06': .5, 'T05': .8, 'T08': .8, 'M22': .8, 'W68': .8,
         'Z84': .5, 'J04': .4, '309': .3, '950': .5, 'E10': .4, 'F65': .4, '673': .3}
    if s in ('K91', 'K92', 'K93', 'Q63', 'Q64', 'V37', 'V39', 'W85', 'W86', 'W87', 'Z24', 'Z31'): return .4
    return t.get(s, 1.)

def read(des, first, last, BI, UT):
    R = [o for o in fetch(des) if not o.get('deprecated') and o.get('ra') not in (None, '') and o['stn'] in OBC and first <= o['obstime'][:10] <= last]
    R = [o for o in R if 'Longitude' in OBC[o['stn']] or o.get('pos1') not in (None, '')]; R.sort(key=lambda o: o['obstime']); n = len(R)
    t, mjd, sg = np.zeros(n), np.zeros(n), np.zeros(n); ob, rd, sp = np.zeros((n, 3)), np.zeros((n, 2)), np.zeros(n, bool)
    for i, o in enumerate(R):
        q = o['obstime'].rstrip('Z'); y, mo, d = int(q[:4]), int(q[5:7]), int(q[8:10]); f = (int(q[11:13]) + (int(q[14:16]) if len(q) > 15 else 0)/60 + (float(q[17:]) if len(q) > 17 else 0)/3600)/24
        d1, d2 = erfa.cal2jd(y, mo, d); mjd[i] = d2 + f
        dt = erfa.dat(y, mo, d, f) + 32.184 if y >= 1972 else 29.07 + .407*(y+(mo-.5)/12-1950) - (y-1950)**2/233                 # TT - UTC, seconds
        tt = d2 + f + dt/86400; du = np.interp(d2+f, UT[0], UT[1], left=0) if y >= 1972 else 0; t[i] = (d1-T0) + tt + erfa.dtdb(d1, tt, (d2+f) % 1, 0, 0, 0)/86400
        E = EPH.get_particle('earth', t[i]); c = OBC[o['stn']]; spin = lambda: erfa.c2t06a(d1, tt, d1, d2+f+du/86400, 0, 0).T
        if 'Longitude' in c and o.get('pos1') in (None, ''): L = math.radians(c['Longitude']); g = spin()@(6378.137*np.array([c['cos']*math.cos(L), c['cos']*math.sin(L), c['sin']]))/AU
        elif (o.get('sys') or '').startswith('ICRF'): g = np.array([float(o['pos%d' % k]) for k in (1, 2, 3)])/(AU if o['sys'] == 'ICRF_KM' else 1); sp[i] = True
        else: g = spin()@np.array(erfa.gd2gc(1, math.radians(float(o['pos1'])), math.radians(float(o['pos2'])), float(o['pos3'] or 0)))/1000/AU
        ob[i] = np.array([E.x, E.y, E.z]) + g; ra, de = float(o['ra']), float(o['dec']); k = NAME.get((o.get('astcat') or '').upper().replace('-', ''))
        if k in CC:
            j = 4*CC.index(k); b = BI[hp.ang2pix(64, ra, de, lonlat=True), j:j+4]; yr = (mjd[i]-51544.5)/365.25; ra -= (b[0]+b[2]*yr/1000)/3600/math.cos(math.radians(de)); de -= (b[1]+b[3]*yr/1000)/3600
        rd[i] = math.radians(ra), math.radians(de); sg[i] = error(o, mjd[i])
    # a night: one site, no gap over half a day (Pan-STARRS 1 and 2 are one site, the Mauna Kea codes another)
    st = np.array([o['stn'] for o in R]); st[st == 'F52'] = 'F51'; st[np.isin(st, ['T14', 'T09', 'T12', 'T10', 'T11', 'T13', 'T15'])] = '568'; ng = np.zeros(n, int); k = 0; seen = {}
    for i in range(n):
        if st[i] in seen and mjd[i]-seen[st[i]][0] < .5: ng[i] = seen[st[i]][1]
        else: ng[i] = k; k += 1
        seen[st[i]] = (mjd[i], ng[i])
    code = np.array([o['stn'] for o in R])
    for q in range(k):
        for s in set(code[ng == q]): w = (ng == q) & (code == s); sg[w] *= max(1, math.sqrt(w.sum()/4))
    return R, t, ob, rd, sg, ng, sp

def start(el, ep):
    """ecliptic elements -> barycentric equatorial state (au, au/day)"""
    a, e = el['a'], el['e']; i, O, w, M = [math.radians(el[k]) for k in ('i', 'om', 'w', 'ma')]; E = M
    for _ in range(200): E -= (E-e*math.sin(E)-M)/(1-e*math.cos(E))
    def rot(x, y):
        X, Y = x*math.cos(w)-y*math.sin(w), x*math.sin(w)+y*math.cos(w); Z = Y*math.sin(i); Y = Y*math.cos(i); X, Y = X*math.cos(O)-Y*math.sin(O), X*math.sin(O)+Y*math.cos(O); q = math.radians(84381.448/3600)
        return np.array([X, Y*math.cos(q)-Z*math.sin(q), Y*math.sin(q)+Z*math.cos(q)])
    b = a*math.sqrt(1-e*e); ed = math.sqrt(GM/a**3)/(1-e*math.cos(E)); r = rot(a*(math.cos(E)-e), b*math.sin(E)); v = rot(-a*math.sin(E)*ed, b*math.cos(E)*ed); s = EPH.get_particle('sun', ep)
    return np.r_[r+[s.x, s.y, s.z], v+[s.vx, s.vy, s.vz]]

def orbit(x, terms, law, ep, t):
    """states and their partial derivatives by variational equations; x = state + the force terms"""
    n, m = len(t), len(x); S = np.zeros((n, 6)); D = np.zeros((n, 6, m))
    for sg in (1, -1):
        I = [i for i in np.argsort(sg*t) if (t[i]-ep)*sg >= 0]
        if not I: continue
        s = rebound.Simulation(); s.t = ep; s.add(x=x[0], y=x[1], z=x[2], vx=x[3], vy=x[4], vz=x[5]); pp = np.zeros(3*(1+m))
        for k in range(m):
            v = s.add_variation(testparticle=0)
            if k < 6: setattr(v.particles[0], ('x', 'y', 'z', 'vx', 'vy', 'vz')[k], 1.)
            else: pp[KIND[terms[k-6]]] = x[k]; pp[3*(1+k)+KIND[terms[k-6]]] = 1.
        ex = assist.Extras(s, EPH); ex.particle_params = pp; ex.alpha, ex.nk, ex.nm, ex.nn, ex.r0 = law; s.dt = sg*1.
        for i in I:
            ex.integrate_or_interpolate(t[i]); p = s.particles[0]; S[i] = p.x, p.y, p.z, p.vx, p.vy, p.vz
            for k in range(m): q = s.particles[1+k]; D[i, :, k] = q.x, q.y, q.z, q.vx, q.vy, q.vz
        ex.detach(s)
    return S, D

def residuals(x, terms, law, ep, t, ob, rd):
    S, D = orbit(x, terms, law, ep, t); r, v = S[:, :3], S[:, 3:]; P = lambda b, q: EPH.get_particle(b, q); sun = np.array([[P('sun', q).x, P('sun', q).y, P('sun', q).z] for q in t]); h = r-sun
    ac = -GM*h/np.linalg.norm(h, axis=1)[:, None]**3; tau = np.linalg.norm(r-ob, axis=1)/CL
    for _ in range(5): d = r-v*tau[:, None]+.5*ac*tau[:, None]**2-ob; rho = np.linalg.norm(d, axis=1); tau = rho/CL
    ra = np.arctan2(d[:, 1], d[:, 0]); de = np.arcsin(d[:, 2]/rho); ea = np.c_[-np.sin(ra), np.cos(ra), 0*ra]; ed = np.c_[-np.sin(de)*np.cos(ra), -np.sin(de)*np.sin(ra), np.cos(de)]
    dp = D[:, :3]-D[:, 3:]*tau[:, None, None]; J = np.stack([np.einsum('ni,nik->nk', ea, dp)/rho[:, None], np.einsum('ni,nik->nk', ed, dp)/rho[:, None]], 1)*R2A
    e = np.c_[((rd[:, 0]-ra+math.pi) % (2*math.pi)-math.pi)*np.cos(de), rd[:, 1]-de]*R2A; u = v-np.array([[P('earth', q).vx, P('earth', q).vy, P('earth', q).vz] for q in t])
    return e, J, np.c_[(u*ea).sum(1), (u*ed).sum(1)]/rho[:, None]*R2A/86400

def lsq(J, W, e):
    N = np.einsum('nji,njk,nkl->il', J, W, J); b = np.einsum('nji,njk,nk->i', J, W, e); s = 1/np.sqrt(np.diag(N)); C = np.linalg.pinv(N*s*s[:, None], rcond=1e-15, hermitian=True)*s*s[:, None]; return C@b, C

def one(row, BI, UT):
    terms = row['terms'].split('+'); ep = float(row['epoch_jd'])-T0; law = [float(row[k]) for k in ('ALN', 'NK', 'NM', 'NN', 'R0')]
    R, t, ob, rd, sg, ng, sp = read(row['des'], row['first'], row['last'], BI, UT); x = np.r_[start({k: float(row[k]) for k in ('a', 'e', 'i', 'om', 'w', 'ma')}, ep), [float(row['jpl_'+k]) for k in terms]]; use = np.ones(len(t), bool)
    for it in range(12):
        e, J, rate = residuals(x, terms, law, ep, t, ob, rd); C = np.zeros((len(t), 2, 2)); C[:, 0, 0] = C[:, 1, 1] = sg**2; C += rate[:, :, None]*rate[:, None]*np.where(sp, 0, 1.)[:, None, None]; W = np.linalg.inv(C)
        for _ in range(12):
            dx, cov = lsq(J[use], W[use], e[use]); p = e-J@dx; c2 = np.einsum('ni,nij,nj->n', p, W, p); new = np.where(use, c2 < max(9., .25*c2[use].max()), c2 < 8.)
            if (new == use).all(): break
            use = new
        x = x+dx; size = np.max(np.abs(dx)/np.sqrt(np.diag(cov)))
        if size < 1e-3: break
    e = e-J@dx; L = []
    for q in np.unique(ng[use]): u = use & (ng != q); L.append((q, *lsq(J[u], W[u], e[u])))
    print('%s: %d of %d positions used, %d nights, converged: %s' % (row['name'], use.sum(), len(t), len(L), size < 1e-2)); out = {}
    for k, name in enumerate(terms, 6):
        s = math.sqrt(cov[k, k]); w = min(L, key=lambda q: abs(x[k]+q[1][k])/math.sqrt(q[2][k, k])); a, sw = x[k]+w[1][k], math.sqrt(w[2][k, k]); i = np.where(ng == w[0])[0]
        print('   %s = %.3g +- %.2g (%.2f sigma; JPL %s +- %s) | without %s, station %s, %d positions: %.3g +- %.2g (%.2f sigma)' % (name, x[k], s, abs(x[k])/s, row['jpl_'+name], row['jpl_s'+name], R[i[0]]['obstime'][:10], '+'.join(sorted({R[j]['stn'] for j in i})), len(i), a, sw, abs(a)/sw), flush=True)
        out[name] = (abs(x[k])/s, abs(a)/sw)
    return out

if __name__ == '__main__':
    os.makedirs(CACHE, exist_ok=True); BI, UT = tables(); T = list(csv.DictReader(open(os.path.join(HERE, 'start.csv'))))
    for a in sys.argv[1:]:
        r = [q for q in T if a in (q['des'], q['name']) or '('+a+')' in q['name']]
        if r: one(r[0], BI, UT)
        else: print(a, 'is not in start.csv')
