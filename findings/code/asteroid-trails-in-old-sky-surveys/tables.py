"""From the objects on the tracks to the published tables (rules: RULES.md, rules.py). Needs search.py and fetch.py to have run. Writes plates.csv, sightings_*.txt,
unnumbered.csv, early_*.csv, controls.csv, counts.json."""
import collections, csv, datetime as dt, gzip, json
from search import *; from rules import *; from coding import *
OUT = os.environ.get("OUT", HERE); os.makedirs(OUT, exist_ok=True)
NAME = {1: "blue, Siding Spring", 2: "red, Siding Spring", 3: "infrared, Siding Spring", 4: "red, ESO", 5: "red, first Palomar", 6: "blue, second Palomar", 7: "red, second Palomar", 8: "infrared, second Palomar", 9: "red, first Palomar"}


def number(s):
    """number of an asteroid from the first five columns of a line of the Minor Planet Center"""
    c = "0123456789ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz"; return 620000 + sum(c.index(x) * 62 ** k for k, x in enumerate(s[4:0:-1])) if s[0] == "~" else c.index(s[0]) * 10000 + int(s[1:5])


def when(l):
    y, m, d = int(l[15:19]), int(l[20:22]), float(l[23:32]); return dt.date(y, m, int(d)).toordinal() + 1721424.5 + d - int(d)


def archive(o):
    """the positions of the Minor Planet Center (number, time in JD, line) and the first known observation of every asteroid: the earliest of JPL's first observation, the oldest position of that archive, and
    1 January of the year with which the Minor Planet Center's own orbit begins, if that year is earlier still (then only the year is known)"""
    L = [l.rstrip("\n") for l in open(path("mpc_numbered.txt"), encoding="latin1") if l[14] not in "sSrRvVxX"]; num = np.array([number(l) for l in L], "i8"); t = np.array([when(l) for l in L]); day = lambda y, m=1, d=1: dt.date(y, m, d).toordinal() + 1721424.5
    first = np.array([day(*map(int, s.split("-"))) if len(s) == 10 and "?" not in s else np.inf for s in o.first]); r = o.row(np.minimum(num, o.id[-1])); ok = o.id[r] == num; np.minimum.at(first, r[ok], t[ok]); only_year = np.zeros(len(first), bool)
    for l in gzip.open(path("MPCORB.DAT.gz"), "rt", encoding="latin1"):
        if len(l) > 160 and l[131:132] == "-" and l[127:131].isdigit() and l[:7].strip() and len(l[:7].strip()) == 5:
            y, i = int(l[127:131]), o.row(number(l[:5]))
            if i < len(o.id) and o.id[i] == number(l[:5]) and day(y + 1) <= first[i]: first[i] = day(y); only_year[i] = True
    return L, num, t, first, only_year


def iso(jd, form="%Y-%m-%dT%H:%M"): return (dt.datetime(2000, 1, 1, 12) + dt.timedelta(days=float(jd) - 2451545)).strftime(form)


def write(name, rows):
    with open(os.path.join(OUT, name), "w", newline="") as f: w = csv.DictWriter(f, rows[0].keys(), lineterminator="\n"); w.writeheader(); w.writerows(rows)


def measure(p, A, H, M, U):
    """what lies on every track and on the four control tracks beside it: several objects, one of the right brightness, one of another brightness, the brightest object, how many, is it a whole trail"""
    q, z = H["plate"], A["plate"]; H["t"], H["ac"] = H["along"] - np.nan_to_num(M[q, 0]), H["across"] - np.nan_to_num(M[q, 1]); s = p.survey[z]; timed = np.isfinite(M[z, 0]) & np.isfinite(A["V"]); v = np.hypot(A["mx"], A["my"]) / 60; full = elongation(v * p.exp[z], np.isin(s, FIRST_PALOMAR)); R = {}
    for x in (0.,) + SIDE:
        c, b = sightings(H, len(z), p.exp, x); fits = (b >= 0) & right_brightness(np.where(b >= 0, H["m"][b], np.nan), A["V"], U[s]); one = timed & (c == 1) & fits
        R[x] = timed & (c >= 2), one, timed & (c == 1) & ~fits, b, c, one & (H["e"][b] > full - .05) & (abs(H["t"][b]) < np.maximum(LATE, 1 / v)) & ~np.isfinite(M[z, 6])
    return R, timed


if __name__ == "__main__":
    p, o, A, H, M, U = load(); R, timed = measure(p, A, H, M, U); n = len(A["ast"]); s = p.survey[A["plate"]]; several, one, other, best, count, whole = R[0.]; sure = several | one; jd = p.mjd[A["plate"]] + 2400000.5 + np.nan_to_num(M[A["plate"], 0]) / 1440
    L, num, t, first, only_year = archive(o); row = o.row(A["ast"]); early = sure & (jd < first[row] - .5); k = np.where(sure)[0]
    # measured before by somebody else? the same asteroid within 75 minutes
    key = num * 10 ** 6 + (t - 2430000) * 10; order = np.argsort(key); key = key[order]; x = A["ast"][k].astype("i8") * 10 ** 6 + (jd[k] - 2430000) * 10; a, b = np.searchsorted(key, x - .5208), np.searchsorted(key, x + .5208); measured = np.zeros(n, bool); measured[k[b > a]] = True
    # controls
    C = []
    for z in range(1, 10):
        for lo, hi in ((0, 16), (16, 17), (17, 18), (18, 19), (19, 22)):
            u = (s == z) & timed & (A["V"] >= lo) & (A["V"] < hi); f = lambda j: ((R[0.][j] & u).sum(), round(float(np.mean([(R[x][j] & u).sum() for x in SIDE])), 2))
            if u.sum(): C.append(dict(survey=NAME[z] + (" (north)" if z == 5 else " (south)" if z == 9 else ""), V_from=lo, V_to=hi, asteroids_there=int(u.sum()), several_pieces=f(0)[0], several_by_chance=f(0)[1], one_object_right_brightness=f(1)[0], one_by_chance=f(1)[1], one_object_other_brightness=f(2)[0], other_by_chance=f(2)[1]))
    write("controls.csv", C)
    # photographs
    N, E = np.bincount(A["plate"][sure], minlength=len(p.id)), np.bincount(A["plate"][early], minlength=len(p.id)); Q = [z for z in np.lexsort((p.mjd, p.survey)) if N[z]]
    write("plates.csv", [dict(plate_id=int(p.id[z]), survey=NAME[p.survey[z]], observatory=dict(PAL="Palomar", SSO="Siding Spring", ESO="La Silla")[p.sitename[z]], plate=p.number[z], field=int(p.field[z]), ra=p.ra[z], dec=p.de[z], middle_UT=iso(p.mjd[z] + 2400000.5 + M[z, 0] / 1440), middle_MJD="%.4f" % (p.mjd[z] + M[z, 0] / 1440), middle_error_min="%.1f" % M[z, 3], middle_from="asteroids and list" if M[z, 8] == 1 else "asteroids", minutes_after_list="%+.1f" % ((p.mjd[z] - p.listed[z]) * 1440 + M[z, 0]), exposure_min=p.exp[z], listed_exposure_min=p.listed_exp[z], note="blue photograph" if int(p.id[z]) in BLUE else "interrupted %+.0f to %+.0f" % tuple(M[z, 6:8]) if np.isfinite(M[z, 6]) else "time uncertain" if M[z, 8] == 2 else "", objects_on_tracks=int(M[z, 2]), asteroids=int(N[z]), before_first_known=int(E[z])) for z in Q])
    # all sightings, packed: one line per photograph
    x, y = tangent(H["ra"][best[k]], H["de"][best[k]], p.ra[A["plate"][k]], p.de[A["plate"][k]]); by = collections.defaultdict(list)
    for j, i in enumerate(k): by[A["plate"][i]].append(pack(int(A["ast"][i]), x[j], y[j], "W" if whole[i] else str(min(9, count[i])), measured[i], int(iso(first[row[i]], "%Y")) if early[i] else None))
    lines = ["%d %s" % (p.id[z], "".join(by[z])) for z in Q]; part, size = 1, 0; f = open(os.path.join(OUT, "sightings_1.txt"), "w")
    for l in lines:
        if size + len(l) > 480000: f.close(); part += 1; size = 0; f = open(os.path.join(OUT, "sightings_%d.txt" % part), "w")
        f.write(l + "\n"); size += len(l) + 1
    f.close()
    z = np.unique(row[k][A["ast"][k] >= 10 ** 7]); write("unnumbered.csv", [dict(asteroid=int(o.id[i]), designation=o.pdes[i]) for i in z])
    # asteroids photographed long before their first known observation: the oldest sighting of each
    g = np.where(early)[0]; g = g[np.lexsort((jd[g], row[g]))]; g = g[np.unique(row[g], return_index=True)[1]]; gain = (first[row[g]] - jd[g]) / 365.25; v = g[gain.round(1) >= 25]; v = v[np.argsort(-(first[row[v]] - jd[v]))]; r5 = lambda z: "%.5f" % z
    W = [dict(asteroid=o.pdes[row[i]], name=o.name[row[i]], first_known=iso(first[row[i]], "%Y" if only_year[row[i]] else "%Y-%m-%d"), photographed=iso(jd[i], "%Y-%m-%d"), years_before="%.1f" % ((first[row[i]] - jd[i]) / 365.25), plate_id=int(p.id[A["plate"][i]]), ra=r5(H["ra"][best[i]]), dec=r5(H["de"][best[i]]), objects="whole trail" if whole[i] else int(count[i]), V="%.1f" % A["V"][i]) for i in v]
    for q in range(0, len(W), 5500): write("early_%d.csv" % (q // 5500 + 1), W[q:q + 5500])
    ok = np.isfinite(M[:, 0]) & (N > 0); many = ok & (M[:, 2] >= 40); late = (p.mjd - p.listed) * 1440 + M[:, 0]; w = whole & sure; lists = ok & (p.survey != 8) & ~p.other & ~np.isin(p.id, list(BLUE)); wrong = lists & (p.exp <= p.listed_exp) & (abs(late) > 10) & (abs(late) > 4 * M[:, 3]) & (M[:, 8] != 2); pc = lambda x, q: [round(float(z), 2) for z in np.percentile(x, q)]; where = np.where(np.isin(p.survey, FIRST_PALOMAR), "Palomar, first survey", np.select([p.sitename == "SSO", p.sitename == "ESO"], ["Siding Spring", "ESO, La Silla"], "Palomar, second survey")); uses = np.unique(H["o"][(abs(H["ac"]) < HALF) & (abs(H["t"]) < p.exp[H["plate"]] / 2 + EDGE) & sure[H["id"]]], return_counts=True)[1]; chance = lambda j: round(float(np.mean([R[x][j].sum() for x in SIDE])), 1); y = lambda z: int((gain.round(1) >= z).sum()); done = np.isfinite(A["V"])
    J = dict(photographs_searched=int((~p.again).sum()), photographs_with_measured_middle=int(np.isfinite(M[:, 0]).sum()), photographs_with_sightings=len(Q), pairs_searched=int(done.sum()), asteroids_searched=int(len(np.unique(A["ast"]))), pairs_on_timed_photographs=int(timed.sum()), sightings=int(sure.sum()), sightings_by_chance=round(chance(0) + chance(1), 1), several_pieces=int(several.sum()), several_by_chance=chance(0), one_object=int(one.sum()), one_by_chance=chance(1), whole_trails=int((whole & sure).sum()),
             one_object_other_brightness_not_counted=int(other.sum()), other_by_chance=chance(2), asteroids=int(len(np.unique(A["ast"][sure]))), objects_of_the_archive_on_these_tracks=len(uses), objects_on_two_tracks=int((uses > 1).sum()), measured_before_by_others=int(measured.sum()), sightings_before_first_known=int(early.sum()), before_first_known_by_chance=round(float(np.mean([((R[x][0] | R[x][1]) & (jd < first[row] - .5)).sum() for x in SIDE])), 1), asteroids_before_first_known=len(g), median_years_before=round(float(np.median(gain)), 1), at_least_years={str(z): y(z) for z in (1, 5, 10, 20, 25, 30, 40)},
             by_telescope={x: dict(photographs=int((ok & (where == x)).sum()), years=[int(iso(f(jd[sure & (where[A["plate"]] == x)]), "%Y")) for f in (np.min, np.max)], sightings=int((sure & (where[A["plate"]] == x)).sum()), by_chance=round(float(np.mean([((R[y][0] | R[y][1]) & (where[A["plate"]] == x)).sum() for y in SIDE])), 1), before_first_known=int((early & (where[A["plate"]] == x)).sum())) for x in ("Palomar, first survey", "Siding Spring", "ESO, La Silla", "Palomar, second survey")},
             by_survey={NAME[z] + (" (north)" if z == 5 else " (south)" if z == 9 else ""): int((sure & (s == z)).sum()) for z in range(1, 10)}, usual_magnitude_difference={str(z): round(float(U[z]), 6) for z in range(1, 10) if np.isfinite(U[z])}, middle_error_min_percentiles_50_90=pc(M[ok, 3], (50, 90)), photographs_with_40_objects=int(many.sum()), their_middle_error_min_percentiles_50_90=pc(M[many, 3], (50, 90)), their_minutes_from_the_list_percentiles_50_90=pc(abs(late[many & lists]), (50, 90)), listed_middle_more_than_10_minutes_off=int(wrong.sum()), about_an_hour_off=int((wrong & (abs(abs(late) - 60) < 2.5)).sum()), photographs_longer_than_listed=int((ok & (p.exp > p.listed_exp)).sum()), blue_photographs=int((ok & np.isin(p.id, list(BLUE))).sum()), photographs_interrupted=int(np.isfinite(M[ok, 6]).sum()), whole_trails_arcsec_along_the_path_from_the_place_at_the_middle_percentiles_50_90=pc(abs(H["t"][best[w]]) * np.hypot(A["mx"][w], A["my"][w]) / 60, (50, 90)), objects_by_arcsec_beside_the_path=[int(z) for z in np.histogram(abs(H["ac"][timed[H["id"]] & (abs(H["t"]) < p.exp[H["plate"]] / 2)]), np.arange(13))[0]], median_arcsec_beside_the_path=round(float(np.median(abs(H["ac"][best[k]]))), 2), oldest=iso(jd[sure].min(), "%Y-%m-%d"), latest=iso(jd[sure].max(), "%Y-%m-%d"))
    json.dump(J, open(os.path.join(OUT, "counts.json"), "w"), indent=1); print(json.dumps(J, indent=1)); np.savez(wpath("sure.npz"), k=k, best=best[k], early=early[k], measured=measured[k], whole=whole[k], count=count[k], M=M, jd=jd[k], mjd=p.mjd, listed=p.listed, first=first, only_year=only_year, wrong=wrong)
