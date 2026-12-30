"""The wrong dates, what the other version says, and what they did to Tycho-2."""
from dates import *
read = lambda n: list(csv.DictReader(open(os.path.join(OUT, n), newline="")))
write = lambda n, head, rows: (lambda f: (csv.writer(f, lineterminator="\n").writerows([head.split(",")] + rows), f.close()))(open(os.path.join(OUT, n), "w", newline=""))
T, g = TYCHO, GAIA; ok = np.where(T["i"] >= 0)[0]; j = T["i"][ok]; TX = np.stack([T["pr"][ok] - g["pr"][j], T["pd"][ok] - g["pd"][j], g["pr"][j], g["pd"][j]]); tr, td = T["ra"][ok], T["de"][ok]; good = (np.hypot(*TX[:2]) < 60) & (np.hypot(*TX[2:]) < 400)


def tycho2(ra, de, h=1.):
    """Tycho-2's motions against Gaia's in the field of a plate: 0 = right, -0.1 = a tenth too small"""
    k = good & (abs(td - de) < h) & (abs(wrap(tr - ra)) * cosd(de) < h); x, y, u, v = TX[:, k]; w = np.ones(k.sum())
    for _ in range(30):
        W = w.sum(); a, b = u - (w * u).sum() / W, v - (w * v).sum() / W; D = (w * (a * a + b * b)).sum(); S = (w * (x * a + y * b)).sum() / D; p, q = x - (w * x).sum() / W - S * a, y - (w * y).sum() / W - S * b; e = np.hypot(p, q); s = np.median(e) / 1.1774; w = np.clip(1 - (e / 5 / s) ** 2, 0, 1) ** 2
    return S, np.sqrt((w * w * (p * a + q * b) ** 2).sum()) / D, int(k.sum())


if __name__ == "__main__":
    R, A = read("plates_roeser.csv"), read("plates_ac2000_north.csv") + read("plates_ac2000_south.csv"); f = lambda r, k: float(r[k]); D, L = [], []
    for r in R:                                                                                        # both versions have a date: where do they differ?
        if not r["date_in_ac2000"] or int(r["stars_with_that_date"]) < 3: continue
        d = f(r, "date_in_ac2000") - f(r, "listed_date"); s, e = f(r, "true_minus_listed_years"), f(r, "error")
        if abs(d) > .0151: D.append([r["observatory"], r["zone"], r["plate"], r["ra"], r["dec"], r["listed_date"], r["date_in_ac2000"], r["stars_with_that_date"], round(d, 2), s, e, "AC 2000.2" if abs(s) > 4 * e and abs(s - d) < 2.5 * e else "Roeser" if abs(s - d) > 4 * e and abs(s) < 2.5 * e else ""])
    D.sort(key=lambda r: -abs(r[8])); write("differences.csv", "observatory,zone,plate,ra,dec,date_roeser,date_ac2000,stars_with_that_date,ac2000_minus_roeser_years,true_minus_roeser_years,error,stars_agree_with", D)
    both = sum(1 for r in R if r["date_in_ac2000"] and int(r["stars_with_that_date"]) >= 3); print("plates with a date in both:", both, "differ:", len(D), "by more than 0.3 years:", sum(abs(r[8]) > .3 for r in D))
    for r in R:
        s, e = f(r, "true_minus_listed_years"), f(r, "error")
        if abs(s) < 5 * e: continue
        d = f(r, "date_in_ac2000") - f(r, "listed_date"); wrong = abs(d) < .02; t = tycho2(f(r, "ra"), f(r, "dec")); L.append([r["observatory"], r["zone"], r["plate"], r["ra"], r["dec"], r["date_in_ac2000"], "wrong" if wrong else "right", r["listed_date"], "wrong", r["date_in_strasbourg_version"], "wrong" if abs(f(r, "date_in_strasbourg_version") - f(r, "listed_date")) < .02 else "right", round(f(r, "listed_date") + s, 1), e, r["stars"], "", round(t[0], 3), round(t[1], 3), t[2]])
    for r in A:
        s, e = f(r, "true_minus_listed_years"), f(r, "error")
        if abs(s) < 5 * e or int(r["stars"]) < 100: continue
        t = tycho2(f(r, "ra"), f(r, "dec")); L.append(["Uccle" if f(r, "dec") > 0 else "Tacubaya", "+35" if f(r, "dec") > 0 else "-13", "", r["ra"], r["dec"], r["listed_date"], "wrong", "", "", "", "", round(f(r, "listed_date") + s, 1), e, r["stars"], r["groups"], round(t[0], 3), round(t[1], 3), t[2]])
    def night(y, ra, de):
        """other plates of AC 2000.2 taken nearby (3.5 degrees in declination, 20 along it) within a day of y"""
        return sorted((float(q["ra"]), q["listed_date"]) for q in A if abs(f(q, "listed_date") - y) < .0031 and abs(f(q, "dec") - de) < 3.5 and 1.5 < abs(wrap(f(q, "ra") - ra)) * cosd(de) < 20)
    for r in L:                                                                                        # did the same telescope work nearby on the listed night? and on that day in the year that the stars point to?
        x = float(r[5]); y = x + round(r[11] - x); r += ["%.3f" % y, " ".join("%s(%s)" % z[::-1] for z in night(x, float(r[3]), float(r[4]))), " ".join("%s(%s)" % z[::-1] for z in night(y, float(r[3]), float(r[4])))] if r[6] == "wrong" else ["", "", ""]
    write("wrong_dates.csv", "observatory,zone,plate,ra,dec,date_ac2000,ac2000_is,date_roeser,roeser_is,date_strasbourg,strasbourg_is,date_from_stars,error,stars,groups,tycho2_slope,tycho2_slope_error,tycho2_stars,date_if_only_the_year_is_wrong,other_plates_nearby_on_the_listed_night(ra),other_plates_nearby_on_that_night(ra)", L)
    Z = [q for q in A if 10 < f(q, "dec") < 18 or 33 < f(q, "dec") < 36.5]; n = [bool(night(f(q, "listed_date") + k, f(q, "ra"), f(q, "dec"))) for q in Z[::5] for k in (-6, -5, -4, -3, 3, 4, 5, 6)]; print("by chance, a plate of the zones of Bordeaux and Uccle meets such a night after a shift by 3 to 6 years in %.1f%% of cases" % (100 * np.mean(n)))
    C = [[r["listed_date"], r["true_minus_listed_years"], "", ""] for r in R[::7] if f(r, "error") < 1.5 and abs(f(r, "true_minus_listed_years")) < 4 * f(r, "error")]
    for r in L: x = r[5] if r[6] == "wrong" else r[7]; C.append([x, ""] + ([round(r[11] - float(x), 1), ""] if r[6] == "wrong" else ["", round(r[11] - float(x), 1)]))
    write("chart.csv", "listed_date,right,wrong_in_ac2000,wrong_in_roeser_only", C)
    XR, XA = residuals(ROESER), residuals(AC); S = []; Q = ac2000(XA)                                   # the stars of the ten plates, for a check by hand
    for n, r in enumerate(L, 1):
        if r[8]: s, X = ROESER, XR; z = {v: k for k, v in ZONES.items()}[r[0]]; G = [(np.where((s["tab"] == z) & (s["zone"] == int(r[1])) & (s["plate"] == int(r[2])))[0], 1.)]
        else: s, X = AC, XA; G = USED[int(Q[np.argmin(abs(Q[:, 0] - float(r[5])) * 100 + abs(wrap(Q[:, 1] - float(r[3]))) + abs(Q[:, 2] - float(r[4])))][-1])]
        S += [[n, g, round(w, 3), "%.5f" % s["ra"][i], "%.5f" % s["de"][i], "%.3f" % s["ep"][i], round(float(X[0, i])), round(float(X[1, i])), round(float(X[2, i]), 1), round(float(X[3, i]), 1), round(float(X[4, i]), 1)] for g, (k, w) in enumerate(G, 1) for i in k if s["i"][i] >= 0]
    write("stars.csv", "row_of_wrong_dates,group,share_of_the_error,ra,dec,listed_date,old_minus_gaia_ra_mas,old_minus_gaia_dec_mas,motion_ra_mas_per_year,motion_dec_mas_per_year,gaia_magnitude", S)
    for r in L: print(*r)
    rng = np.random.default_rng(1); q = [tycho2(f(r, "ra"), f(r, "dec")) for r in [A[i] for i in rng.choice(len(A), 400, False)]]; z = np.array([x[0] for x in q if x[2] > 60]); print("400 other plates of AC 2000.2: Tycho-2 slope median %.4f, 68%% within %.4f, largest %.3f" % (np.median(z), np.percentile(abs(z - np.median(z)), 68), abs(z).max()))
