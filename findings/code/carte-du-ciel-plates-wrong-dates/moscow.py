"""Did a second typing of the printed volumes have the same wrong dates? The Tycho Reference Catalogue (Hog et al. 1998) drew the motions of its stars from their places of 1991.25 (Tycho) and from the Astrographic Catalogue as typed in Moscow from 1987 to 1994."""
from dates import *
from stars import _lines
T0, HALF = 1991.25, 1.05; read = lambda n: list(csv.DictReader(open(os.path.join(OUT, n), newline=""))); f = lambda r, k: float(r[k])


def _trc():
    R = np.fromiter(((float(l[13:25]), float(l[26:38]), float(l[39:45]), float(l[46:52]), int(l[117:119]) - 1) for l in _lines("trc/catalog.dat.gz")), dtype=np.dtype((float, 5))); return dict(ra=R[:, 0], de=R[:, 1], pr=R[:, 2], pd=R[:, 3], plates=R[:, 4].astype(int))


T = cached("trc", _trc); T["i"] = cached("trc_in_gaia", lambda: find(dict(T, ep=np.full(len(T["ra"]), 2000.)), 1.))["i"]; g = GAIA
T = {k: v[T["i"] >= 0] for k, v in T.items()}; j = T["i"]; X = np.stack([T["pr"] - g["pr"][j], T["pd"] - g["pd"][j], g["pr"][j], g["pd"][j], g["mag"][j]]); good = (np.hypot(*X[:2]) < 60) & (np.hypot(*X[2:4]) < 400)
of = np.full(len(g["ra"]), -1); k = np.where(AC["i"] >= 0)[0]; of[AC["i"][k]] = k; ac = of[j]; num, ep = AC["num"][ac], AC["ep"][ac]                                                      # the same star in AC 2000.2: its plates and their mean date
way = np.stack([wrap(T["ra"] - T["pr"] * 8.75 / MAS / cosd(T["de"]) - AC["ra"][ac]) * cosd(T["de"]), T["de"] - T["pd"] * 8.75 / MAS - AC["de"][ac]]) * MAS                                # and its way (mas) from there to 1991.25


def share(k, phi, right=None):
    """how much of the expected effect phi the motions show, with its error: 1 = this typing has the wrong date as well, 0 = it has the right one. Next to an offset, a linear distortion and a brightness term.
    With `right` (the true mean dates of the stars' old places in AC 2000.2) the errors of these places are taken out first: both typings start from the same measurements of the plates."""
    x, y, u, v, m = X[:, k]
    if right is not None: x, y = X[:2, k] - (way[:, k] - X[2:4, k] * (T0 - right)) / (T0 - ep[k])
    n = len(k); B = np.c_[np.ones(n), wrap(T["ra"][k] - T["ra"][k[0]]) * cosd(T["de"][k]), T["de"][k] - T["de"][k[0]], m - m.mean()]; q = B.shape[1]; D = np.zeros((2 * n, 2 * q + 1)); D[:n, :q] = D[n:, q:-1] = B; D[:, -1] = np.r_[phi * u, phi * v]; z = np.r_[x, y]; cap = np.tile(np.minimum(1, CAP / np.maximum(np.hypot(u, v), 1e-6)), 2); W = cap
    for _ in range(40):
        S = np.linalg.lstsq(D * W[:, None], z * W, rcond=None)[0]; R = z - D @ S; sg = max(.3, 1.4826 * np.median(abs(R))); W = np.tile(np.clip(1 - (np.hypot(R[:n], R[n:]) / sg / 5.5) ** 2, 0, 1), 2) * cap
    return S[-1], np.sqrt(((R * W) ** 2).sum() / max(1, (W ** 2).sum() - 2 * q - 1) * np.linalg.pinv((D * W[:, None]).T @ (D * W[:, None]))[-1, -1])


def field(ra, de): return np.where(good & (ac >= 0) & (abs(T["de"] - de) < HALF) & (abs(wrap(T["ra"] - ra)) * cosd(de) < HALF))[0]


if __name__ == "__main__":
    L, S = [], []; number = {v: k for k, v in ZONES.items()}
    for n, r in enumerate(read("wrong_dates.csv"), 1):
        bad = r["ac2000_is"] == "wrong"; old, stars = f(r, "date_ac2000"), f(r, "date_from_stars"); wrong, true = (old, stars) if bad else (f(r, "date_roeser"), old); k = field(f(r, "ra"), f(r, "dec"))
        if r["date_roeser"]: k = k[np.isin(j[k], ROESER["i"][(ROESER["tab"] == number[r["observatory"]]) & (ROESER["zone"] == int(r["zone"])) & (ROESER["plate"] == int(r["plate"]))])]        # the stars of this plate
        other = np.where(num[k] > 1, (num[k] * ep[k] - old) / np.maximum(num[k] - 1, 1), old); on = np.where(num[k] > 1, (other > 1890.5) & (other < 1951.5), abs(ep[k] - old) < .0015); k, other = k[on], other[on]          # mean date of the star's other plates
        b, c = T0 - wrong, T0 - other; phi = b * (wrong - true) / (b * b + (T["plates"][k] - 1) * c * c)                  # least squares through the place of 1991 and those of the old plates, one of them with a wrong date
        s, t = share(k, phi), share(k, phi, ep[k] + (true - old) / num[k]); L.append([n, r["observatory"], r["zone"], r["plate"], wrong, "both" if r["ac2000_is"] == r["roeser_is"] else "AC 2000.2" if bad else "Roeser", true, round(float(np.median(phi)), 4), *["%.2f" % v for v in s + t], len(k)]); print(*L[-1])
        S += [[n, "%.5f" % T["ra"][a], "%.5f" % T["de"][a], T["plates"][a], "%.4f" % p, *["%.1f" % v for v in X[:, a]]] for a, p in zip(k, phi)]
    for n, head, rows in (("moscow.csv", "row_of_wrong_dates,observatory,zone,plate,wrong_date,wrong_in,right_date,expected_effect_on_the_motions,share_seen,error,share_seen_second_way,error_second_way,stars", L), ("moscow_stars.csv", "row_of_wrong_dates,ra,dec,old_plates,expected_effect,trc_minus_gaia_motion_ra,trc_minus_gaia_motion_dec,motion_ra,motion_dec,gaia_magnitude", S)):
        with open(os.path.join(OUT, n), "w", newline="") as h: csv.writer(h, lineterminator="\n").writerows([head.split(",")] + rows)
    for name, q in (("the five that are wrong in AC 2000.2", [r for r in L if r[5] != "Roeser"]), ("Toulouse and Paris", [r for r in L if r[5] == "Roeser" and r[1] in ("Toulouse", "Paris")])):
        for a in (8, 10): s, e = np.array([r[a:a + 2] for r in q], float).T; w = e ** -2; print(name, "mean share %.2f +- %.2f, chi2 about it %.1f for %d plates" % ((w * s).sum() / w.sum(), w.sum() ** -.5, (w * (s - (w * s).sum() / w.sum()) ** 2).sum(), len(q)))
    A = read("plates_ac2000_north.csv") + read("plates_ac2000_south.csv"); P = []
    for i in np.random.default_rng(1).choice(len(A), 2000, False):                                              # other fields: is the error of such a slope what the fit says?
        k = field(f(A[i], "ra"), f(A[i], "dec"))
        if len(k) >= 40: P.append(share(k, 1 / T["plates"][k]) + share(k, 1 / T["plates"][k], ep[k]))
    P = np.array(P)
    for a in (0, 2): s, e = P[:, a:a + 2].T; print("%d other fields: median slope %.4f, 68%% within %.2f times the error, 95%% within %.2f, largest %.1f" % (len(P), np.median(s), *np.percentile(abs(s / e), [68, 95]), abs(s / e).max()))
