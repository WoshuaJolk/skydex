"""Nine values in three tables of pulsars and black holes. Offline, standard library only, a second or two."""
import csv, math, os
H = os.path.dirname(os.path.abspath(__file__))
rd = lambda n: list(csv.DictReader(open(os.path.join(H, n), encoding='utf8')))
C = {r['pulsar']: r for r in rd('cells.csv')}; R = rd('pairs.csv')
ok = True
def t(name, cond, text):
    global ok; ok &= bool(cond); print('ok  ' if cond else 'FAIL', name, '|', text)
near = lambda a, b, r=.005: abs(a/b-1) < r
# 1. agreement of the two tables (Omega Centauri and M2 left out)
tol = {'P': .001, 'Pdot': .3, 'Pb': .01, 'x': .01}; tot = agr = 0
for q, n in (('P', 'spin period'), ('Pdot', 'period derivative'), ('Pb', 'orbital period'), ('x', 'orbit size')):
    L = [(r['pulsar'], float(r['list_value']), float(r['atnf_value'])) for r in R if r['quantity'] == q]
    bad = [a for a, u, v in L if abs(u/v-1) > tol[q]]
    sh = sum(abs(L[i][1]/L[(i+1) % len(L)][2]-1) > tol[q] for i in range(len(L)))
    tot += len(L); agr += len(L)-len(bad)
    t(n, sh/len(L) >= .9, '%d of %d agree; shifted by a row, %d of %d are flagged; apart: %s' % (len(L)-len(bad), len(L), sh, len(L), ', '.join(bad)))
print('     all four: %d of %d agree' % (agr, tot))
# 2. the cells
pd = lambda f, fd: -fd/f**2
v = pd(90.287332005426, -5.4693e-15); t('B1620-26', near(v, 67.09e-20), 'period derivative from the paper %.4g, list shows -5.4693e-20' % v)
v = pd(546.36058616286, -1.2962e-14); P = 1/546.36058616286; Pb = 1.19786323*86400
lim = v-P*(0.86e-12-2*1.08e-12)/Pb
t('J1835-3259B', near(v, 4.342e-20), 'observed %.4g; intrinsic limit from the orbital drift at 2 sigma %.3g (list shows 6.65e-20)' % (v, lim)); ok &= near(lim, 6.65e-20, .01)
v = pd(178.7007498973, -6.1727e-15); t('J0514-4002E', near(v, 1.933e-19), 'paper: %.4g (printed 1.9330e-19); from the ATNF F1: %.3g' % (v, pd(178.7007498973, 7.3e-26)))
f = 96.362234567; a, b, c = pd(f, .675e-15), -7.3e-21, pd(f, 7.1851e-17)
t('J1641+3627A', 9 < a/b < 11 and .9 < c/b < 1.1, 'from printed f-dot %.3g, printed period derivative %.3g, 2026 paper %.4g' % (a, b, c))
f = 76.633768847072; P = 1/f; Pb = .73135857362*86400; drift = P*5.924e-12/Pb
a, b = pd(f, -7.67252e-14), 1.306465e-18
t('J1748-2446aw', near(a/b, 10) and near(b-drift, 8.3411e-20), 'from f-dot %.4g, printed %.4g; minus the orbital drift term %.4g leaves %.3g and %.3g; the paper prints 8.3411e-20' % (a, b, drift, a-drift, b-drift))
m = lambda x, pb: x**3/4.925490947e-6*(2*math.pi/pb/86400)**2
e, g = m(.0573450, .158477359), m(.07015, .158477359); need = (1.47578e-5*4.925490947e-6/(2*math.pi/.158477359/86400)**2)**(1/3)
t('J1701-3006E', near(g, 1.47578e-5, .001) and near(m(.0573449, .2054870463), 4.7951e-6, .001), 'mass function printed 1.47578e-5; from 0.0573450 %.4g, from 0.07015 %.6g; size needed %.5f' % (e, g, need))
# BlackCAT
B = rd('blackcat.csv'); n = sum(r['status'] == 'agrees' for r in B)
t('BlackCAT', n/len(B) >= .8, '%d of %d values read agree with the named papers; apart: %s' % (n, len(B), '; '.join(r['object']+' '+r['quantity'] for r in B if r['status'] != 'agrees')))
t('V4641 Sgr', near(1/1.58, .633) and near(1/1.42, .704), 'named paper 1/2.2 = %.2f (%.2f to %.2f); 2001 paper 1/1.50 = %.2f (%.2f to %.2f), page shows 0.63 to 0.70' % (1/2.2, 1/2.4, 1/2, 1/1.5, 1/1.58, 1/1.42))
mf = lambda k, h: h*3600*(k*1e3)**3/(2*math.pi*1.32712e20)
t('J1753.5-0127', near(mf(692, 3.2443), 4.6, .02) and near(mf(808, 3.2443), 7.4, .01), 'mass functions, each a lower limit on the mass: 692 km/s gives %.1f, 808 km/s gives %.1f (paper: >4.6 and >7.4)' % (mf(692, 3.2443), mf(808, 3.2443)))
print('\nALL CHECKS PASS' if ok else '\nSOME CHECK FAILED')
# 3. chart
six = {'B1620-26', 'J1835-3259B', 'J0514-4002E', 'B1639+36A', 'J1748-2446aw'}
with open(os.path.join(H, 'chart.csv'), 'w', newline='') as o:
    o.write('atnf,list,group\n')
    for r in R:
        if r['quantity'] != 'Pdot': continue
        u, w = float(r['list_value']), float(r['atnf_value'])
        k = 'Five of the values here' if r['pulsar'] in six else ('The tables agree' if abs(u/w-1) <= .3 else 'Apart for other or open reasons')
        o.write('%.4g,%.4g,%s\n' % (abs(w)/1e-20, abs(u)/1e-20, k))
raise SystemExit(0 if ok else 1)
