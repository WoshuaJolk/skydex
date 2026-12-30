"""Did the star change within one visit of SPHEREx? Plain Python, no packages.

ln(light) between 3.0 and 5.02 micrometers = one spectrum for all visits (smooth curve, a knot every 0.1 micrometers)
 + for every visit its own level, tilt and bend over the color
 + in the tested visit a change over time ("course").
gain   = how much better the fit gets by the course (difference of chi square over the scatter that is left)
change = first to last day of the visit, size = highest minus lowest value of the course, both in ln(light)
"""
import math

KNOTS = [math.log((3.0 + 2.02 * k / 20) / 3.9) for k in range(21)]


def middle(q):
    q = sorted(q)
    n = len(q)
    return q[n // 2] if n % 2 else (q[n // 2 - 1] + q[n // 2]) / 2


def spectrum(x):
    "19 numbers of a natural cubic spline at the color x"
    end = KNOTS[-1]

    def d(j):
        a, b = max(x - KNOTS[j], 0), max(x - end, 0)
        return (a ** 3 - b ** 3) / (end - KNOTS[j])
    last = d(19)
    return [50 * (d(j) - last) for j in range(19)]


def solve(rows, y):
    "least squares by turning the columns at right angles, the largest first; columns that add nothing get 0"
    n, m = len(rows[0]), len(rows)
    cols = [[r[j] for r in rows] for j in range(n)]
    norm = [math.sqrt(sum(v * v for v in c)) or 1.0 for c in cols]
    cols = [[v / k for v in c] for c, k in zip(cols, norm)]
    left, y, order, up = list(range(n)), list(y), [], {}
    q = {}
    while left:
        size = {j: math.sqrt(sum(v * v for v in cols[j])) for j in left}
        j = max(left, key=size.get)
        if size[j] < 1e-9:
            break
        left.remove(j)
        for again in range(2):                      # twice, against rounding
            for k in order:
                s = sum(a * b for a, b in zip(q[k], cols[j]))
                up[k, j] = up.get((k, j), 0) + s
                cols[j] = [a - s * b for a, b in zip(cols[j], q[k])]
        s = math.sqrt(sum(v * v for v in cols[j]))
        up[j, j] = s
        q[j] = [v / s for v in cols[j]]
        order.append(j)
        for k in left:
            s = sum(a * b for a, b in zip(q[j], cols[k]))
            up[j, k] = up.get((j, k), 0) + s
            cols[k] = [a - s * b for a, b in zip(cols[k], q[j])]
    right = {}
    for j in order:
        right[j] = sum(a * b for a, b in zip(q[j], y))
        y = [a - right[j] * b for a, b in zip(y, q[j])]
    out = [0.0] * n
    for a in range(len(order) - 1, -1, -1):
        j = order[a]
        out[j] = (right[j] - sum(up.get((j, k), 0) * out[k] for k in order[a + 1:])) / up[j, j]
    return [v / k for v, k in zip(out, norm)], y    # the numbers and what is left over


def ready(pictures, tested):
    "the pictures of the at most five nearest visits with 12 or more pictures, and the part of the fit without a course"
    p = [r for r in pictures if 3.0 <= r['color'] <= 5.02 and r['camera'] > 3 and r['visit'] >= 0]
    count = {}
    for r in p:
        count[r['visit']] = count.get(r['visit'], 0) + 1
    use = sorted(sorted((v for v in sorted(count) if count[v] >= 12), key=lambda v: abs(v - tested))[:5])
    p = [r for r in p if r['visit'] in use]
    base, y, e = [], [], []
    for r in p:
        x = math.log(r['color'] / 3.9)
        base.append([x ** k if r['visit'] == v else 0.0 for k in range(3) for v in use] + spectrum(x))
        y.append(math.log(r['light']))
        e.append(math.hypot(r['error'] / r['light'], .02))
    return p, base, y, e


def fit(base, extra, y, e, keep):
    rows = [[v / e[i] for v in base[i] + extra[i]] for i in keep]
    q, left = solve(rows, [y[i] / e[i] for i in keep])
    return q, sum(v * v for v in left)


def test(pictures, tested):
    p, base, y, e = ready(pictures, tested)
    days = [r['day'] for r in p if r['visit'] == tested]
    a, b = min(days), max(days)
    T = [(r['day'] - a) / (b - a) - .5 if r['visit'] == tested else None for r in p]
    extra = [[t, t * t - 1 / 12] if t is not None else [0.0, 0.0] for t in T]
    keep = list(range(len(p)))
    for turn in range(4):                           # pictures more than 5 scatters off are left out, at most 1 in 10
        q, _ = fit(base, extra, y, e, keep)
        r = [abs(y[i] - sum(u * v for u, v in zip(q, base[i] + extra[i]))) / e[i] for i in range(len(p))]
        s = max(1.0, 1.4826 * middle([r[i] for i in keep]))
        new = [i for i in range(len(p)) if r[i] < 5 * s]
        if len(new) < .9 * len(p):
            limit = sorted(r)[math.ceil(.9 * len(p)) - 1]
            new = [i for i in range(len(p)) if r[i] <= limit]
        if new == keep:
            break
        keep = new
    q, c1 = fit(base, extra, y, e, keep)
    _, c0 = fit(base, [[] for _ in p], y, e, keep)
    c = sorted((p[i]['day'], q[-2] * extra[i][0] + q[-1] * extra[i][1]) for i in keep if T[i] is not None)
    return dict(gain=(c0 - c1) / max(1.0, c1 / max(len(keep) - len(q), 5)), change=c[-1][1] - c[0][1],
                size=max(v for _, v in c) - min(v for _, v in c), pictures=len(c), chi=(c0, c1),
                set=(p, base, y, e, keep))


def course(z, tested, shape):
    "chi square and size of a course with one number, for the same pictures as in test()"
    p, base, y, e, keep = z['set']
    first = min(r['day'] for r in p if r['visit'] == tested)
    q, c = fit(base, [[shape(r['day'] - first) if r['visit'] == tested else 0.0] for r in p], y, e, keep)
    return c, q[-1]
