"""Plan 6: the Giant Ring and the Big Ring in clouds that their discoverers never used, and is the gravity excess at the Giant Ring chance?
usage: python rings.py power | places VOLUME SEED N | look | joint | eight SEED N"""
from fresh import *
import leftout
from lib import _in_box

PURE = {"DESI": 0.70, "left out": 0.80}  # real clouds in the two samples (iron lines; DESI spectra), fixed before the look


def samples(lo, hi):
    """Two samples without a cloud in common: ours that no SDSS list holds, and those of the SDSS list that failed the discoverers' cuts."""
    return {"DESI": package(All(), lo, hi), "left out": leftout.LeftOut().package(lo, hi)}


def counts(A, S, R=None):
    return [Fast(A, G).count(R) if R is not None else A.count(G) for G in S.values()]


def places(name, seed, n):
    """Usual scatter: the volume at random places of the northern sky, more than its own radius and 15 degrees away from home."""
    A, lo, hi, claim = volumes()[name]
    S, rng, rows, t = samples(lo, hi), np.random.default_rng(int(seed)), [], 0
    f = [Fast(A, G) for G in S.values()]
    home = [x.count()[1] for x in f]  # expected numbers only
    v = S["left out"]["v"]
    while len(rows) < int(n) and t < 60 * int(n):
        t += 1
        u = v[rng.integers(len(v))]
        if u @ A.c > np.cos(np.radians(15)):
            continue
        R = random_rot(A.c, u, rng)
        q = [x.count(R) for x in f]
        if q[1][1] < 0.7 * home[1] or q[0][1] + q[1][1] < 0.7 * sum(home):
            continue
        rows.append(dict(volume=name, ra=round(float(radec(u)[0][0]), 1), dec=round(float(radec(u)[1][0]), 1), desi=q[0][0], desi_expected=round(float(q[0][1]), 2), left_out=q[1][0], left_out_expected=round(float(q[1][1]), 2)))
    print(name, len(rows), "places of", t, "; expected at home", np.round(home, 1))
    (WORK / "rings").mkdir(exist_ok=True)
    save(WORK / "rings" / f"{name.replace(' ', '_').replace(',', '')}_{seed}.csv", rows)


def table():
    out = {}
    for f in sorted((WORK / "rings").glob("*.csv")):
        for r in csv_rows(f):
            out.setdefault(r["volume"], []).append([float(r[k]) for k in ("desi", "desi_expected", "left_out", "left_out_expected")])
    return {k: np.array(v) for k, v in out.items()}


def csv_rows(f):
    import csv

    return list(csv.DictReader(open(f)))


def reading(q):
    """Excess in real clouds: both samples in one number."""
    q = np.atleast_2d(q)
    return (q[:, 0] + q[:, 2] - q[:, 1] - q[:, 3]) / (PURE["DESI"] * q[:, 1] + PURE["left out"] * q[:, 3])


def power():
    T, V = table(), volumes()
    for k, o in T.items():
        x, rng, claim = reading(o), np.random.default_rng(2), V[k][3]
        s = x.std(ddof=1)
        r = np.repeat(o, 50, 0)
        add = rng.poisson(claim * PURE["DESI"] * r[:, 1]) + rng.poisson(claim * PURE["left out"] * r[:, 3])
        y = reading(r + np.c_[add, 0 * add, 0 * add, 0 * add])
        print(f"{k}: {len(o)} places, mean {x.mean():+.3f}, scatter {s:.3f}; claimed {claim}: {claim / s:.1f} scatters; a ring of that strength stands 3 scatters out in {100 * (y > 3 * s).mean():.0f}%, and without a ring the claim is ruled out in {100 * (x + 3 * s < claim).mean():.0f}% (at 2 scatters {100 * (x + 2 * s < claim).mean():.0f}%)")


def look():
    T, rows, S = table(), [], {}
    for k, (A, lo, hi, claim) in volumes().items():
        if k == "Giant Arc":
            continue
        if (lo, hi) not in S:
            S[lo, hi] = samples(lo, hi)
        q = np.array([x for G in S[lo, hi].values() for x in A.count(G)], float)
        o, x = T[k], reading(q)[0]
        y = reading(o)
        s = y.std(ddof=1)
        verdict = "confirmed" if x > 3 * s else "ruled out" if x + 3 * s < claim else "undecided"
        rows.append(dict(volume=k, claimed=claim, desi=int(q[0]), desi_expected=round(q[1], 1), left_out=int(q[2]), left_out_expected=round(q[3], 1), found=int(q[0] + q[2]), expected=round(q[1] + q[3], 1), if_real=round(q[1] + q[3] + claim * (PURE["DESI"] * q[1] + PURE["left out"] * q[3]), 1), excess=round(x, 3), scatter=round(s, 3), places=len(o), share_as_high=round(float((y >= x).mean()), 3), below_claim=round((claim - x) / s, 2), verdict=verdict))
        print(rows[-1])
    save("rings_fresh.csv", rows)


def eight(seed, n):
    """How often is one of eight readings as high as at the Giant Ring without the arc? All eight volumes turned together over Planck's map."""
    import weigh
    from scipy.spatial.transform import Rotation

    sky, V, rng = weigh.Sky("lensing"), weigh.volumes(), np.random.default_rng(int(seed))
    W = {k: weigh.Weigher(weigh.template(A, sky.weight), [(A.c, A.rad + np.radians(12))], sky) for k, (A, c) in V.items()}
    rows, t = [], 0
    while len(rows) < int(n) and t < 100 * int(n):
        t += 1
        R = Rotation.random(random_state=rng).as_matrix()
        if np.degrees(Rotation.from_matrix(R.T @ sky.R).magnitude()) < 25:
            continue
        # every centre must lie on the seen sky and clear of the Milky Way, as the real ones do
        if min(abs((R @ w.c)[2]) for w in W.values()) < 0.5 or min(sky.mask[weigh.hp.vec2pix(weigh.NS, *(R @ w.c))] for w in W.values()) == 0:
            continue
        x = {k: w(R) for k, w in W.items()}
        if min(b for a, b in x.values()) < 0.7:
            continue
        rows.append({k: round(float(a), 4) for k, (a, b) in x.items()})
    print(len(rows), "of", t)
    (WORK / "eight").mkdir(exist_ok=True)
    if rows:
        save(WORK / "eight" / f"{seed}.csv", rows)


PURE_REST = 0.72  # the clouds that the ring's authors plot are cleaner than the others (0.97), so what remains of the left-out ones is less so


def repaired():
    """After the look. A check found that the Giant Ring was not drawn with the cuts of the Big Ring, as the plan says, but from clouds that both
    Anand et al. and the authors' own finder saw, also below those cuts. Some of our "left out" clouds had therefore been used. The paper's
    figure shows all 1688 clouds of its field (tables/ring_clouds.csv of round one). Here they are taken out, and the expected
    number is scaled by the share of left-out clouds that the paper does not plot, by spectrum quality, in the same field outside the ring."""
    import giant_ring

    paper = read_table("ring_clouds.csv")
    pv, pz = vec(*(np.array([float(r[k]) for r in paper]) for k in ("ra", "dec"))), np.array([float(r["z"]) for r in paper])
    lo, hi = giant_ring.LOW, giant_ring.HIGH
    S, T, V, rows = samples(lo, hi), table(), volumes(), []
    G, L = S["left out"], leftout.LeftOut()
    a = 2.0 / 206265
    f = 0.004 / a
    seen = lambda v, z: np.isfinite(cKDTree(np.c_[pv, pz / f]).query(np.c_[v, z / f], distance_upper_bound=a, p=np.inf)[0])
    cv = G["v"][G["ap"]]
    used = seen(cv, G["az"])
    D = S["DESI"]
    print("left-out clouds that the paper plots:", used.sum(), "; DESI's", seen(D["v"][D["ap"]], D["az"]).sum())
    field = _in_box(*radec(cv), (180, 250, 30, 60))  # the field of the paper's figure
    # quality classes of a sightline: quasars that pass the old cuts or not, in quarters of signal-to-noise
    sn, uq = L.sn[G["ii"]], L.usedq[G["ii"]]
    e = [np.quantile(sn[uq == b], (0.25, 0.5, 0.75)) for b in (False, True)]
    cl = np.where(uq, 4 + np.digitize(sn, e[1]), np.digitize(sn, e[0]))
    rng = np.random.default_rng(12)
    for k, (A, l, h, claim) in V.items():
        if not k.startswith("Giant Ring"):
            continue
        inn = A.inside(G["ax"])
        m = field & ~inn
        free = 1 - np.bincount(cl[G["ap"][m]], weights=used[m], minlength=8) / np.bincount(cl[G["ap"][m]], minlength=8)
        s = np.array(G["T"].query_ball_point(A.c, 2 * np.sin(A.rad / 2)), int)
        e = A.expect(G["v"][s], G["lam"][s], G["sv"][s], G["zg"], G["H"])
        n2, e2, e_all = int((inn & ~used).sum()), float((e * free[cl[s]]).sum()), float(e.sum())
        n1, e1 = A.count(D)
        o = T[k]
        share = e2 / e_all
        read = lambda a, b, c, d: (a + c - b - d) / (PURE["DESI"] * b + PURE_REST * d)
        many = np.repeat(o, 20, 0)
        thin = rng.binomial(many[:, 2].astype(int), share)  # the usual scatter for the smaller sample: clouds at random places thinned alike
        y = read(many[:, 0], many[:, 1], thin, many[:, 3] * share)
        real = read(many[:, 0] + rng.poisson(claim * PURE["DESI"] * many[:, 1]), many[:, 1], thin + rng.poisson(claim * PURE_REST * many[:, 3] * share), many[:, 3] * share)
        x, sd, sr = read(n1, e1, n2, e2), y.std(ddof=1), real.std(ddof=1)
        verdict = "confirmed" if x > 3 * sd else "ruled out" if x + 3 * sd < claim else "disfavoured" if x + 2 * sd < claim else "undecided"
        rows.append(dict(volume=k, claimed=claim, desi=n1, desi_expected=round(e1, 1), never_used=n2, never_used_expected=round(e2, 1), taken_out=int((inn & used).sum()), found=n1 + n2, expected=round(e1 + e2, 1), if_real=round(e1 + e2 + claim * (PURE["DESI"] * e1 + PURE_REST * e2), 1), excess=round(x, 3), scatter=round(sd, 3), below_claim=round((claim - x) / sd, 2), scatter_if_real=round(sr, 3), below_claim_if_real=round((claim - x) / sr, 2), share_of_real_rings_as_low=round(float((real <= x).mean()), 4), verdict=verdict))
        print(rows[-1], "plain share", round(1 - used[m].mean(), 3))
    save("rings_repaired.csv", rows)


def joint():
    """One matter density for all tracers of the ring, and the turned skies."""
    T = {r["volume"]: r for r in csv_rows(TAB / "rings_repaired.csv")}
    g = lambda k: (float(T[k]["excess"]), float(T[k]["scatter"]))
    a, rows = np.linspace(-1, 1.5, 2501), []
    ring, cut = "Giant Ring", "Giant Ring without the arc"
    GRAVITY = {ring: (0.539, 0.23), cut: (0.726, 0.26)}  # round one
    sets = [
        ("main", ring, dict(gravity=GRAVITY[ring], sdss_galaxies=(0.0987, 0.07), clouds=g(ring))),
        ("DESI galaxies in place of SDSS", ring, dict(gravity=GRAVITY[ring], desi_galaxies=(-0.02, 0.08), clouds=g(ring))),
        ("galaxies alone", ring, dict(sdss_galaxies=(0.0987, 0.07))),
        ("without the galaxies", ring, dict(gravity=GRAVITY[ring], clouds=g(ring))),
        ("without the arc's volume", cut, dict(gravity=GRAVITY[cut], sdss_galaxies=(0.0703, 0.077), clouds=g(cut))),
    ]
    for name, vol, D in sets:
        L = np.zeros(len(a))
        for k, (x, s) in D.items():
            b, sb = (1.0, 0.0) if k == "gravity" else (2.1, 0.21) if "galaxies" in k else (1.05, 0.16)
            bb = np.linspace(b - 3 * sb, b + 3 * sb, 61) if sb else np.array([b])  # the gathering strength is uncertain: averaged over
            w = np.exp(-0.5 * ((bb - b) / sb) ** 2) if sb else np.ones(1)
            L += np.log((np.exp(-0.5 * ((x - np.outer(a, bb)) / s) ** 2) * w).sum(1) / w.sum())
        p = np.exp(L - L.max())
        p /= p.sum()
        m = (a * p).sum()
        s = np.sqrt(((a - m) ** 2 * p).sum())
        gx, gs = GRAVITY[vol]
        claim = 0.40 / 1.05
        odds = np.exp(np.interp(claim, a, L) - np.interp(0, a, L))
        rest = {k: v for k, v in D.items() if k != "gravity"}
        rows.append(dict(set=name, matter_excess=round(m, 3), error=round(s, 3), limit_95=round(a[np.searchsorted(np.cumsum(p), 0.95)], 3), claim=round(claim, 2), claim_below_by=round((claim - m) / s, 1), gravity_above_by=round((gx - m) / np.hypot(gs, s), 2), odds_claim_against_none=float(f"{odds:.2g}"), verdict="ruled out" if m + 3 * s < claim else "not ruled out"))
        print(rows[-1])
    save("rings_joint.csv", rows)


def turned():
    O = [r for f in sorted((WORK / "eight").glob("*.csv")) for r in csv_rows(f)]
    k = list(O[0])
    x = np.array([[float(r[q]) for q in k] for r in O])
    s = x.std(0, ddof=1)
    top = (x / s).max(1)
    print(len(x), "turned skies; scatter", dict(zip(k, s.round(3))))
    rows = [dict(skies=len(x), highest_at_least=t, share=round(float((top >= t).mean()), 4)) for t in (2.0, 2.5, 2.8, 3.0)]
    six = [i for i, q in enumerate(k) if q not in ("Giant Ring", "Giant Ring, seen by eye")]
    rows += [dict(skies=len(x), highest_at_least=2.8, share=round(float(((x / s)[:, six].max(1) >= 2.8).mean()), 4), only="six separate giants")]
    for r in rows:
        print(r)
    save("rings_turned_skies.csv", rows)


if __name__ == "__main__":
    globals()[sys.argv[1]](*sys.argv[2:])
