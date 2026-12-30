"""Recalculates the counts of this entry from novae-light.csv. Plain Python 3, no packages: python3 numbers.py
1. our rule: one bump at 4.49 micrometers for each nova, who passes
2. both places at once: strength near 4.487 (magnesium or aluminum) and near 4.528 (argon)
3. the shares with their 95% ranges, and the count by age"""
import csv, math, os

HERE = os.path.dirname(os.path.abspath(__file__))


def median(z):
    z = sorted(z)
    n = len(z)
    return z[n // 2] if n % 2 else (z[n // 2 - 1] + z[n // 2]) / 2


def fit(A, y, w):
    """weighted least squares: coefficients and the inverse matrix"""
    n = len(A[0])
    M = [[sum(w[i] ** 2 * A[i][j] * A[i][k] for i in range(len(A))) for k in range(n)]
         + [sum(w[i] ** 2 * A[i][j] * y[i] for i in range(len(A)))]
         + [float(j == k) for k in range(n)] for j in range(n)]
    for c in range(n):
        p = max(range(c, n), key=lambda r: abs(M[r][c]))
        if abs(M[p][c]) < 1e-12:
            return None
        M[c], M[p] = M[p], M[c]
        M[c] = [x / M[c][c] for x in M[c]]
        for r in range(n):
            if r != c and M[r][c]:
                M[r] = [a - M[r][c] * b for a, b in zip(M[r], M[c])]
    return [M[j][n] for j in range(n)], [M[j][n + 1:] for j in range(n)]


def visits(days):
    """number of the visit for each picture: a gap of more than 30 days starts a new one"""
    order = sorted(range(len(days)), key=lambda i: days[i])
    v, k = [0] * len(days), 0
    for a, b in zip(order, order[1:]):
        k += days[b] - days[a] > 30
        v[b] = k
    return v


def bumps(rows, middles, width):
    """a tilted line, a level for each visit, bumps of fixed place and width. Returns heights, errors, rest"""
    rows = [r for r in rows if 4.25 <= r[1] <= 4.85]
    v = visits([r[0] for r in rows])
    B = [[math.exp(-.5 * ((r[1] - m) / width) ** 2) for m in middles] for r in rows]
    if len(middles) == 1 and (sum(b[0] > .5 for b in B) < 3 or sum(b[0] <= .5 for b in B) < 8):
        return None
    A = [B[i] + [rows[i][1] - 4.5] + [float(v[i] == k) for k in range(max(v) + 1)] for i in range(len(rows))]
    f = [r[2] for r in rows]
    e = median([r[3] for r in rows])
    w = [1 / math.sqrt(r[3] ** 2 + e ** 2) for r in rows]
    near = [any(b > .5 for b in x) for x in B]
    keep = [True] * len(rows)
    for _ in range(3):
        use = [i for i in range(len(rows)) if keep[i]]
        q = fit([A[i] for i in use], [f[i] for i in use], [w[i] for i in use])
        if q is None:
            return None
        c, C = q
        rest = [(f[i] - sum(a * b for a, b in zip(A[i], c))) * w[i] for i in range(len(rows))]
        m = median([rest[i] for i in use])
        s = max(1.4826 * median([abs(rest[i] - m) for i in use]), 1e-9)
        used, keep = keep, [abs(rest[i]) < 5 * s or near[i] for i in range(len(rows))]
    n = sum(keep) - len(A[0])
    if n < 1:
        return None
    s = math.sqrt(sum(rest[i] ** 2 for i in range(len(rows)) if keep[i]) / n)
    if keep != used:  # errors from the points that are kept at the end
        use = [i for i in range(len(rows)) if keep[i]]
        C = fit([A[i] for i in use], [f[i] for i in use], [w[i] for i in use])[1]
    H = []
    for k in range(max(v) + 1):
        i_ = [i for i in range(len(rows)) if v[i] == k and near[i]]
        if len(i_) >= 2:
            H.append(sum((f[i] - sum(a * b for a, b in zip(A[i][1:], c[1:]))) * B[i][0] * w[i] ** 2 for i in i_)
                     / sum(B[i][0] ** 2 * w[i] ** 2 for i in i_))
    return [(c[j], s * math.sqrt(C[j][j])) for j in range(len(middles))], H


def rule(rows):
    """our rule: the smaller score of all points and of those without the highest point on the line; None: no answer"""
    q = bumps(rows, [4.49], .03)
    if q is None:
        return None
    if min(q[1]) <= 0:
        return -99.
    top = max((r for r in rows if abs(r[1] - 4.49) < .03 * 1.1774), key=lambda r: r[2])
    p = bumps([r for r in rows if r is not top], [4.49], .03)
    if p is None or min(p[1]) <= 0:
        return -99.
    return min(q[0][0][0] / q[0][0][1], p[0][0][0] / p[0][0][1])


def beta_share(x, a, b):
    """share of the beta distribution (a, b) below x, by continued fraction"""
    if x <= 0 or x >= 1:
        return float(x >= 1)
    if x > (a + 1) / (a + b + 2):
        return 1 - beta_share(1 - x, b, a)
    front = math.exp(math.lgamma(a + b) - math.lgamma(a) - math.lgamma(b) + a * math.log(x) + b * math.log(1 - x)) / a
    c, d, h = 1., 1 / (1 - (a + b) * x / (a + 1)), 0.
    h = d
    for m in range(1, 300):
        for u in (m * (b - m) * x / ((a + 2 * m - 1) * (a + 2 * m)),
                  -(a + m) * (a + b + m) * x / ((a + 2 * m) * (a + 2 * m + 1))):
            d = 1 / (1 + u * d)
            c = 1 + u / c
            h *= c * d
    return front * h


def share(k, n):
    """k of n in percent with its 95% range (Jeffreys)"""
    q = []
    for p in (.025, .975):
        lo, hi = 0., 1.
        for _ in range(60):
            m = (lo + hi) / 2
            lo, hi = (m, hi) if beta_share(m, k + .5, n - k + .5) < p else (lo, m)
        q.append(100 * lo)
    return '%d of %d: %.0f%%, range %.0f to %.0f%%' % (k, n, 100 * k / n, 0 if k == 0 else q[0], q[1])


def table(name):
    return list(csv.DictReader(open(os.path.join(HERE, name))))


if __name__ == '__main__':
    light, half = {}, {}
    for r in table('novae-light.csv'):
        light.setdefault(r['name'], []).append([float(r[k]) for k in ('date_mjd', 'wavelength_um', 'light_mJy', 'error_mJy')])
        half[r['name']] = r['half']
    age = {r['nova']: float(r['years_first_look']) for r in table('strengths.csv')}
    blind = {r['what_it_was']: r['final_answer'] for r in table('blind-answers.csv')}
    print('nova            half   score  rule  blind       near 4.487       near 4.528  (millijanskys)')
    yes = {}
    for n in sorted(light, key=lambda n: age[n]):
        s, t = rule(light[n]), bumps(light[n], [4.487, 4.528], .018)[0]
        yes[n] = s >= 3
        print('%-14s  %-5s  %5s  %-4s  %-11s  %7.2f +- %5.2f  %7.2f +- %5.2f' % (
            n, half[n], '-' if s < -90 else '%.1f' % s, 'LINE' if yes[n] else 'no', blind.get(n, '(practice)'), *t[0], *t[1]))
    known = [n for n in light if half[n] != 'paper']
    seen = {'our rule': yes, 'blind': {n: blind[n] == 'line' for n in known}}
    print()
    print('learning half', share(sum(yes[n] for n in known if half[n] == 'learn'), 25))
    print('test half    ', share(sum(yes[n] for n in known if half[n] == 'test'), 25))
    for w, y in seen.items():
        print('%-9s all  ' % w, share(sum(y[n] for n in known), len(known)))
        for a, b in ((0, 4), (4, 10), (10, 99)):
            z = [n for n in known if a <= age[n] < b]
            print('          first look %d to %d years after: %d of %d' % (a, b, sum(y[n] for n in z), len(z)))
    print('blind, cannot tell:', sum(blind[n] == 'cannot tell' for n in known), 'of', len(known))
    others = [r['final_answer'] for r in table('blind-answers.csv') if r['what_it_was'] in ('empty place', 'ordinary star')]
    print('blind, empty places and ordinary stars called a line:', others.count('line'), 'of', len(others))
    print('eruptions that are no novae:', share(0, 12))
