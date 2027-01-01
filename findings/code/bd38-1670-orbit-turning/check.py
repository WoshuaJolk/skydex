"""BD+38 1670: does the orbit turn? Python standard library only, offline, well under a minute."""
import csv, math, os
H = os.path.dirname(os.path.abspath(__file__)); TAU = 2*math.pi; T0 = 2453500.0
R = list(csv.DictReader(open(os.path.join(H, 'velocities.csv'))))
get = lambda s: [(float(r['jd']), float(r['velocity_km_s']), float(r['error_km_s'])) for r in R if r['set'] == s]
old, gaia, ir = get('old'), get('gaia'), get('infrared')

def curve(t, P, lam, k, h, K, rate=0.0, t0=T0):
    """Velocity with long axis at atan2(h,k) on day t0, turning by rate (radians per century). P runs from node to node."""
    e = min(math.hypot(k, h), .95); w = math.atan2(h, k)+rate*(t-t0)/36525
    M = (lam+TAU*(t-t0)/P-w) % TAU; E = M+e*math.sin(M)
    for _ in range(10): E -= (E-e*math.sin(E)-M)/(1-e*math.cos(E))
    f = 2*math.atan2(math.sqrt(1+e)*math.sin(E/2), math.sqrt(1-e)*math.cos(E/2))
    return K*(math.cos(f+w)+e*math.cos(w))

def solve(A, b):
    n = len(b); A = [r[:]+[b[i]] for i, r in enumerate(A)]
    for i in range(n):
        p = max(range(i, n), key=lambda r: abs(A[r][i])); A[i], A[p] = A[p], A[i]
        for r in range(n):
            if r != i:
                f = A[r][i]/A[i][i]; A[r] = [x-f*y for x, y in zip(A[r], A[i])]
    return [A[i][n]/A[i][i] for i in range(n)]

def fit(fun, x, step):
    """Levenberg-Marquardt least squares; fun gives scaled residuals."""
    r = fun(x); c = sum(a*a for a in r); L = 1e-2; n = len(x)
    for _ in range(80):
        J = []
        for j in range(n):
            y = x[:]; y[j] += step[j]; J.append([(a-b)/step[j] for a, b in zip(fun(y), r)])
        N = [[sum(a*b for a, b in zip(J[i], J[j])) for j in range(n)] for i in range(n)]; g = [-sum(a*b for a, b in zip(J[i], r)) for i in range(n)]
        for _ in range(12):
            d = solve([[N[i][j]*(1+L if i == j else 1)+(1e-6 if i == j else 0) for j in range(n)] for i in range(n)], g); y = [a+b for a, b in zip(x, d)]; s = fun(y); z = sum(a*a for a in s)
            if z < c: break
            L *= 4
        else: break
        done = c-z < 1e-7; x, r, c, L = y, s, z, L/6
        if done: break
    return x, c, N

def err(N, v):
    return math.sqrt(sum(a*b for a, b in zip(v, solve(N, v))))

ST = [1e-3, 1e-4, 1e-4, 1e-4, 1e-3]
def single(D, label):
    t0 = sum(d[0] for d in D)/len(D); best = None
    for l in range(0, 6, 2):
        for w in range(0, 6, 2):
            q = fit(lambda q: [(curve(t, *q[:5], t0=t0)+q[5]-v)/s for t, v, s in D], [85.19, l, .24*math.cos(w), .24*math.sin(w), 22, 64], ST+[1e-3])
            if best is None or q[1] < best[1]: best = q
    x, c, N = best; red = c/(len(D)-6); e = math.hypot(x[2], x[3]); ew = err(N, [0, 0, -x[3]/e**2, x[2]/e**2, 0, 0])*math.sqrt(max(red, 1))
    w = math.degrees(math.atan2(x[3], x[2])+(math.pi if x[4] < 0 else 0)) % 360
    print('%-6s %d velocities, middle %.1f: period %.3f d, e %.3f, long axis %.1f +- %.1f deg, K %.2f, reduced chi2 %.2f' % (label, len(D), 2000+(t0-2451545)/365.25, x[0], e, w, math.degrees(ew), abs(x[4]), red))
    return x, t0, max(red, 1)**.5
def joint(Ds, turn, shape=False):
    n = len(Ds); best = None
    def fun(q):
        out = []
        for i, D in enumerate(Ds):
            for t, v, s in D:
                c = curve(t, *q[:5], rate=q[5+n] if turn else 0); m = c+q[5+i]
                if shape: m += q[5+n+2*i]*(c/20)**2+q[6+n+2*i]*(c/20)**3
                out.append((m-v)/s)
        return out
    for P in (85.17, 85.19, 85.21):
        for l in range(0, 6, 2):
            for w in range(0, 6, 2):
                q = fit(fun, [P, l, .24*math.cos(w), .24*math.sin(w), 22]+[64]*n+([5.] if turn else [0.]*2*n if shape else []), ST+[1e-3]*n+([1e-3] if turn else [1e-3]*2*n if shape else []))
                if best is None or q[1] < best[1]: best = q
    return best

print('1. Each set alone'); a = single(old, 'old'); b = single(gaia, 'Gaia')
print('2. Both sets together (own zero point each)')
F, T, S = joint([old, gaia], False), joint([old, gaia], True), joint([old, gaia], False, True); n = len(old)+len(gaia)
rate = math.degrees(T[0][7]); er = math.degrees(err(T[2], [0]*7+[1]))
print('   fixed orbit chi2 %.0f; with a squared and a cubed velocity error per instrument %.0f; turning orbit %.0f, %d velocities' % (F[1], S[1], T[1], n))
print('   turning rate %.0f +- %.0f deg per century' % (rate, er))
print('3. The two infrared velocities of 2001, not used in the fits: second minus first')
d = lambda q, t0=T0, r=0: curve(ir[1][0], *q[:5], rate=r, t0=t0)-curve(ir[0][0], *q[:5], rate=r, t0=t0)
print('   measured %.1f; turning orbit %.1f; old orbit %.1f; Gaia orbit %.1f km/s' % (ir[1][1]-ir[0][1], d(T[0], r=T[0][7]), d(a[0], a[1]), d(b[0], b[1])))
print('4. Masses'); K, P, e, inc = 21.7257, 85.19986, .245309, math.radians(131.7678)
fm = 1.03615e-7*K**3*P*(1-e*e)**1.5/math.sin(inc)**3
for m1 in (.842, .66):
    m2 = .8
    for _ in range(200): m2 = (fm*(m1+m2)**2)**(1/3)
    print('   star %.3f gives companion %.3f solar masses' % (m1, m2))
a1 = K*P*86400*math.sqrt(1-e*e)/TAU/math.sin(inc)/1.495978707e8; B = .818/1.660; beta = B-2.8703655/13.9132478/a1*B
print('   share of the light from the companion %.3f, or %.3f of the light of the star' % (beta, beta/(1-beta)))
print('5. Causes, degrees per century'); G = 1.32712440018e20; c = 299792458.; M1, M2 = .842, .818; nn = TAU/(85.18*86400); aa = (G*(M1+M2)/nn**2)**(1/3); cy = 36525*86400; e = .242
print('   relativity %.3f' % math.degrees(3*G*(M1+M2)*nn/(c*c*aa*(1-e*e))*cy))
print('   tides in the bright star %.6f' % math.degrees(15*.015*nn*(M2/M1)*(6.957e8/aa)**5*(1+1.5*e*e+e**4/8)/(1-e*e)**5*cy))
for q in (1, .5, 1/3):
    eta = q/(1+q)**2; ai = aa*math.sqrt(math.radians(rate)/cy/nn/(.75*eta)*(1-e*e)**2); p = TAU*math.sqrt(ai**3/(G*M2)); print('   companion a close pair with mass ratio %.2f: period %.1f d gives the measured rate; brighter one moves at up to %.0f km/s' % (q, p/86400, TAU*ai*q/(1+q)/p/1e3*math.sin(inc)))
C = list(csv.DictReader(open(os.path.join(H, 'controls.csv'))))
print('6. Controls: %d binaries, largest chi2 gain from turning %.1f, largest rate over error %.1f' % (len(C), max(float(r['chi2_gain']) for r in C), max(abs(float(r['rate_deg_per_century']))/float(r['rate_err']) for r in C)))
if __name__ == '__main__':
    import sys
    if '--chart' in sys.argv:
        x = T[0]; w = csv.writer(open(os.path.join(H, 'chart.csv'), 'w', newline='')); w.writerow(['phase', 'velocity_km_s', 'group'])
        for D, z, g in ((old, x[5], '1987 to 1992, 29 velocities'), (gaia, x[6], 'Gaia, 19 velocities')):
            for p, v in sorted(((((x[1]/TAU+(t-T0)/x[0]) % 1), v-z) for t, v, s in D)): w.writerow(['%.3f' % p, '%.2f' % v, g])
