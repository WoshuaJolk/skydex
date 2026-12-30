"""Puts the evidence together and writes the tables of this folder. See RULES.md."""
import csv, json, pickle, time, urllib.parse, urllib.request
from logs import *
OUT = os.environ.get("OUT", HERE); CODES = {l[:3]: l[30:].strip() for l in re.sub(r"<[^>]*>", "", open(path("ObsCodes.html"), encoding="utf8", errors="replace").read()).split("\n")}
KIND = {"A": ("several asteroids", "confirmed"), "C": ("Odessa 1947", "confirmed"), "B": ("plate log", "confirmed"), "T": ("published twice", "confirmed"), "N": ("other asteroid at the right time", "confirmed"), "D": ("whole hours", "probable"), "E": ("whole day", "probable")}
DAY = 23.9345                                                                                                        # hours: one turn of the sky, a day by the stars


def table(name, head, rows):
    with open(os.path.join(OUT, name), "w", newline="") as f: w = csv.writer(f, lineterminator="\n"); w.writerow(head.split(",")); w.writerows(rows)


def date(j):
    f = (j + .5) % 1; a = int(j + .5 - f + .1) + 32044; b = (4 * a + 3) // 146097; a -= 146097 * b // 4; c = (4 * a + 3) // 1461; a -= 1461 * c // 4; m = (5 * a + 2) // 153
    d = a - (153 * m + 2) // 5 + 1 + round(f, 5); return "%d %02d %08.5f" % (100 * b + c - 4800 + m // 10, m + 3 - 12 * (m // 10), d)


def sky(p, i, ut):
    """heights of the Sun and of the asteroid above the horizon (degrees, without refraction)"""
    site = p.site[i]; lat = np.arctan2(site[:, 2], site[:, 1] * .99330562); t = tt(ut); s = body(0, 10, t) - body(0, 3, t) - body(3, 399, t); a, d = np.radians(p.ra[i]), np.radians(p.de[i]); out = []
    c = (t - 2451545) / 36525; z1, z2, th = (np.radians(x / 3600) for x in (2306.2181 * c + .30188 * c * c, 2306.2181 * c + 1.09468 * c * c, 2004.3109 * c - .42665 * c * c))                    # precession from J2000 to the date
    for v in (s / np.sqrt((s * s).sum(1))[:, None], np.stack([np.cos(d) * np.cos(a), np.cos(d) * np.sin(a), np.sin(d)], 1)):
        x, y, z = v.T; x, y = x * np.cos(z1) - y * np.sin(z1), x * np.sin(z1) + y * np.cos(z1); x, z = x * np.cos(th) - z * np.sin(th), x * np.sin(th) + z * np.cos(th); h = np.radians(sidereal(ut) + site[:, 0]) - np.arctan2(y, x) - z2
        out.append(np.degrees(np.arcsin(np.sin(lat) * z + np.cos(lat) * np.sqrt(1 - z * z) * np.cos(h))))
    return out


def horizons(want):
    """right ascension and declination from JPL Horizons, kept in horizons.json: want = {"number|code": [Julian dates UT]}"""
    f = path("horizons.json"); H = json.load(open(f)) if os.path.exists(f) else {}
    for n, (key, T) in enumerate(sorted(want.items())):
        num, code = key.split("|"); T = sorted({"%.6f" % x for x in T} - set(H.get(key, {}))); q = dict(format="text", COMMAND=f"'{num};'", OBJ_DATA="'NO'", MAKE_EPHEM="'YES'", EPHEM_TYPE="'OBSERVER'", CENTER=f"'{code}@399'", TLIST="'" + " ".join(T) + "'", TLIST_TYPE="'JD'", TIME_TYPE="'UT'", QUANTITIES="'1'", ANG_FORMAT="'DEG'", EXTRA_PREC="'YES'", CSV_FORMAT="'YES'")
        if not T: continue
        for k in range(5):
            try: t = urllib.request.urlopen("https://ssd.jpl.nasa.gov/api/horizons.api?" + urllib.parse.urlencode(q, safe="'"), timeout=90).read().decode(); L = t.split("$$SOE")[1].split("$$EOE")[0].strip().split("\n"); break
            except Exception: time.sleep(5 * (k + 1))
        H.setdefault(key, {}).update({x: [float(z) for z in l.split(",")[3:5]] for x, l in zip(T, L)}); json.dump(H, open(f, "w"))
    return H


def astdys(want):
    """for every line: 1 if AstDyS uses it for its orbit, 0 if it throws it out; for every asteroid: the first date that AstDyS uses. want = {number: [lines]}"""
    out, start = {}, {}; os.makedirs(path("rwo"), exist_ok=True); url = "https://newton.spacedys.com/~astdys2/mpcobs/numbered/%d/%s.rwo"
    for num, lines in want.items():
        f = path("rwo/%s.rwo" % num); last = max(jd(int(l[15:19]), int(l[20:22]), float(l[23:32])) for l in lines)
        for part in ({"Range": "bytes=0-1100000"}, {}):                                                             # the oldest lines come first; the whole file only if they don't reach far enough
            if not os.path.exists(f): open(f, "wb").write(urllib.request.urlopen(urllib.request.Request(url % (int(num) // 1000, num), headers=part), timeout=300).read())
            L = []
            for l in open(f, encoding="latin1"):
                try: L.append((jd(int(l[17:21]), int(l[22:24]), float(l[25:38])), l[180:183], int(l[50:52]) * 15 + int(l[53:55]) / 4 + float(l[56:62]) / 240, l[183:].split()[-2]))
                except (ValueError, IndexError): pass
            if max(x[0] for x in L) > last + 1 or not part: break
            os.remove(f)
        for l in lines: t = jd(int(l[15:19]), int(l[20:22]), float(l[23:32])); m = [x[3] for x in L if abs(x[0] - t) < 1e-5 and x[1] == l[77:80] and abs(x[2] - angle(l[32:44])[0] * 15) < .01]; out[l] = m[0] if m else ""
        start[num] = min((x[0] for x in L if x[3] == "1"), default=0)
    return dict(used=out, start=start)


def too_faint(p, rows):
    """more than a magnitude fainter than all but one in a thousand of the good positions of this observatory within ten years: probably another object"""
    i = rows[0]; k = np.where((p.code == p.code[i]) & p.ok & (p.r < 3 * p.sigma) & (abs(p.year - p.year[i]) <= 10))[0]; return len(k) > 20 and p.mag[rows].min() > np.percentile(p.mag[k], 99.9) + 1


def scattered(p, v):
    """no two asteroids of the case share a printed time, and more other asteroids of that night are off as well: on a busy night chance can join them"""
    r = v["rows"]; t = np.rint(p.ut[r] * 1e5); own = set(p.num[r]); k = (p.code == p.code[r[0]]) & (p.night == p.night[r[0]]) & p.off; return all(len(set(p.num[r][t == x])) < 2 for x in set(t)) and len(set(p.num[k]) - own) > len(own)


def exact(v):
    """a whole number of hours, if the measured change agrees with it within 2 errors and 4 minutes"""
    k = round(v["s"] * 24); return float(k) if 0 < abs(k) < 24 and abs(v["s"] * 24 - k) <= min(48 * v["es"], .07) and v["es"] < .06 * HOUR else None


def classify(p, A, one, turn=0):
    """the rules of RULES.md, for the real offsets or (turn) for a control; returns the cases, and how many candidates each rule leaves out"""
    ev, used, out = [], set(), collections.Counter(); k = np.where((p.code == "086") & p.ok & (p.ut > jd(1947, 7, 20.)) & (p.ut < jd(1947, 11, 5.)))[0]; used.update(k)

    def add(kind, v, hours, by_paper=False):
        if used & set(v["rows"]): return
        s, a = sky(p, v["rows"], p.ut[v["rows"]] + hours * HOUR)
        for reason, bad in (("contradicted", v.get("contradicted", False) and not by_paper), ("in daylight", s.max() > -6 or a.min() < 5), ("too faint", too_faint(p, v["rows"])), ("busy night", kind == "A" and scattered(p, v))):
            if bad: out["%s: %s" % (KIND[kind][0], reason)] += 1; return
        ev.append(dict(v, kind=kind, hours=hours)); used.update(v["rows"])
    for v in sorted((v for v in A if confirmed(p, dict(v, contradicted=False))), key=lambda v: -v["asteroids"]): add("A", v, exact(v) or v["s"] * 24)
    if not turn:                                                                                                     # these two kinds have no control
        for v in twice(p)[0]: add("T", v, v["s"] * 24, True)
        after = np.hypot(*Tracks(p, k)(np.arange(len(k)), -.125)); out["Odessa 1947: positions that don't fit three hours earlier"] = int(((after >= p.r[k]) | (after >= 60)).sum()); G = collections.defaultdict(list)
        for i, r in zip(k, after):
            if r < p.r[i] and r < 60: G[round(p.ut[i] * 1e5)].append(int(i))
        C = neighbours(p, [dict(rows=v, s=-.125, es=.01) for v in G.values()]); out["Odessa 1947: positions, contradicted"] = sum(len(v["rows"]) for v in C if v["contradicted"]); G = collections.defaultdict(list)
        for v in C:
            if not v["contradicted"]: G[p.night[v["rows"][0]]] += v["rows"]
        ev += [dict(v, kind="C", hours=-3.) for v in judge(p, [(np.array(v), -.125) for v in G.values()])]
    for v in neighbours(p, by_log(p, used, 1, turn), turn): add("B", v, exact(v) or v["s"] * 24)
    for v in neighbours(p, by_neighbour(p, used, 1, turn), turn): add("N", v, round(v["known"] * 24, 3))
    for v in one:
        if whole(v): add("E", v, whole(v) / 24 * DAY) if abs(whole(v)) >= 24 else add("D", v, float(whole(v)))
    G = collections.defaultdict(list)                                                                                # one case per observatory, night, kind and change
    for v in ev: G[(v["kind"], id(v)) if v["kind"] in "AC" else (v["kind"], p.code[v["rows"][0]], p.night[v["rows"][0]], v.get("plate", 0) if v["kind"] == "B" else round(v["hours"], 1))].append(v)
    ev = []
    for V in G.values():
        v = V[0]
        if len(V) > 1:
            w = np.array([x["es"] for x in V]) ** -2.; rows = [i for x in V for i in x["rows"]]; v = dict(v, rows=rows, s=float((w * [x["s"] for x in V]).sum() / w.sum()), es=float(w.sum() ** -.5), fit=sum(x["fit"] for x in V if "fit" in x), n=len(rows), asteroids=len(set(p.num[rows])))
            if v["kind"] == "B": v["hours"] = exact(v) or v["s"] * 24
        ev.append(v)
    return neighbours(p, ev, turn), out


def exchange(p, ev):
    """the asteroids have a second position close to the changed time, which in turn stands right at the printed time of the first: the times of two plates or exposures are exchanged.
    Sets the changes to their difference and adds the second positions, even if they are less than 5 sigma off"""
    where = {i: v for v in ev for i in v["rows"]}; new = []
    for v in ev:
        if v["kind"] in "CT" or v.get("exchanged"): continue
        J = [next((int(j) for j in np.where((p.num == p.num[i]) & (p.code == p.code[i]) & p.ok & (abs(p.ut - p.ut[i] - v["s"]) < max(3 * v["es"], 3 * MINUTE)))[0] if j not in v["rows"] and abs(p.ut[j] - p.ut[i]) > 5 * MINUTE), None) for i in v["rows"]]
        if None in J or len(set(J)) < len(J): continue
        d = p.ut[J] - p.ut[v["rows"]]; T = Tracks(p, J); n = np.arange(len(J)); a, b = (np.hypot(x / T.p.sx[J], y / T.p.sy[J]) for x, y in (T(n, 0.), T(n, -d)))
        if (b < 3).all() and (b < a - 1).all():
            hours = float(d.mean()) * 24; w = where.get(J[0])
            if w is None: w = dict(judge(p, [(np.array(J), -float(d.mean()))])[0], kind=v["kind"]); new.append(w)
            v.update(hours=hours, exchanged=True); w.update(hours=-hours, exchanged=True)
    return neighbours(p, ev + new)


def digit(p, i):
    """how far off is the place at its printed time if one digit of it is changed in the best way (arcsec)?"""
    best = 9e9; l = str(p.line[i]); x0, y0 = angle(l[32:44])[0] * 15, angle(l[44:56])[0]
    for k in range(32, 56):
        if l[k].isdigit():
            for c in "0123456789":
                m = l[:k] + c + l[k + 1:]; best = min(best, float(np.hypot(p.X[i] + wrap(angle(m[32:44])[0] * 15 - x0) * np.cos(np.radians(y0)) * 3600, p.Y[i] + (angle(m[44:56])[0] - y0) * 3600)))
    return best


def copy(p, i):
    """the same measurement (same place within 1.5 arcsec) in the archive under another time at which it stands right"""
    k = np.where((p.num == p.num[i]) & (p.code == p.code[i]) & p.ok & (p.r < 3 * p.sigma) & (abs(p.ut - p.ut[i]) > 6 * MINUTE) & (abs(p.ut - p.ut[i]) < 3))[0]; k = k[np.hypot((p.ra[k] - p.ra[i]) * np.cos(np.radians(p.de[i])), p.de[k] - p.de[i]) * 3600 < 1.5]; return int(k[0]) if len(k) else None


if __name__ == "__main__":
    p = Positions(); R = pickle.load(open(path("search.pkl"), "rb"))
    for turn, (A, B) in R.items(): neighbours(p, A, turn); neighbours(p, B, turn)
    A, one = R[0]; ev, out = classify(p, A, one); ev = exchange(p, ev); pairs = twice(p)[1]; odd = {i: digit(p, i) for v in ev for i in v["rows"]}; twin = {i: copy(p, i) for v in ev for i in v["rows"]}
    ev.sort(key=lambda v: (p.code[v["rows"][0]], p.ut[v["rows"]].min(), p.num[v["rows"][0]])); want, lines = {}, {}; used = {i for v in ev for i in v["rows"]}
    for v in ev:
        for i in v["rows"]:
            want.setdefault("%d|%s" % (p.num[i], p.code[i]), []).extend([round(float(p.ut[i]), 6), round(float(p.ut[i] + v["hours"] * HOUR), 6)])
            for j in (i, twin[i]):
                if j is not None: lines.setdefault(str(p.num[j]), []).append(str(p.line[j]))
    H = horizons(want); U = astdys(lines); far = lambda i, t: (lambda q: float(np.hypot(wrap(p.ra[i] - q[0]) * np.cos(np.radians(p.de[i])), p.de[i] - q[1]) * 3600))(H["%d|%s" % (p.num[i], p.code[i])]["%.6f" % round(float(t), 6)])
    P, N, S = [], [], []; r2 = lambda x: "" if x is None else round(float(x), 2); field = lambda i, a, b: str(p.line[i])[a:b].strip()
    for q, v in enumerate(ev, 1):
        i = np.array(v["rows"]); kind, status = KIND[v["kind"]]; t0, t1 = p.ut[i], p.ut[i] + v["hours"] * HOUR; (s0, h0), (s1, h1) = sky(p, i, t0), sky(p, i, t1); says, (dh, name) = verdict(p, v) if v["kind"] != "C" else ("", (0, "")); j = next((twin[x] for x in v["rows"] if twin[x] is not None), None)
        numbers = order(name, v["hours"] * HOUR) if says == "printed" and p.code[i[0]] != "024" else ""
        witness = "times exchanged" if v.get("exchanged") else "%s in %s" % (field(j, 15, 32), field(j, 72, 77)) if v["kind"] == "T" else v.get("plate", "") if v["kind"] in "BN" else name if says else ""
        N.append([q, p.night[i[0]], p.code[i[0]], CODES[p.code[i[0]]], status, kind, date(t0.min()), r2(v["hours"]), r2(v["s"] * 24), r2(v["es"] * 24), len(i), len(set(p.num[i]))] + [len(set(p.num[v[x]])) for x in ("with", "quiet", "against", "neither")] + [r2(v.get("fit")), r2(v.get("printed")) if v["kind"] == "A" else "", r2(v.get("offset")) if v["kind"] == "A" else "", r2(v.get("equinox")) if v["kind"] == "A" else "", round(s0.max(), 1), round(s1.max(), 1), round(h0.min(), 1), round(h1.min(), 1), says, r2(dh) if says else "", numbers, round(max(odd[x] for x in v["rows"]), 1), witness])
        for j in i[np.argsort(p.ut[i], kind="stable")]:
            early = (U["start"][str(p.num[j])] - p.ut[j]) / 365.25; c = twin[j]; P.append([q, p.num[j], NAME[int(p.num[j])], p.code[j], field(j, 72, 77), field(j, 15, 32), r2(v["hours"]), date(p.ut[j] + v["hours"] * HOUR), field(j, 32, 44), field(j, 44, 56), status, kind, round(far(j, p.ut[j]), 1), round(far(j, p.ut[j] + v["hours"] * HOUR), 1), U["used"][str(p.line[j])], round(early, 1) if early > .1 else "", field(c, 15, 32) if c is not None else "", U["used"][str(p.line[c])] if c is not None else ""])
        for j in sorted(set(v["with"]) - used): S.append([q, p.num[j], p.code[j], field(j, 72, 77), field(j, 15, 32), r2(v["hours"]), field(j, 32, 44), field(j, 44, 56), round(p.r[j], 1)])
    table("positions.csv", "case,number,name,observatory,publication,printed_ut,change_hours,corrected_ut,printed_ra,printed_dec,status,evidence,arcsec_off_at_printed_time,arcsec_off_at_corrected_time,used_by_astdys,years_before_first_used_by_astdys,right_copy_in_the_archive,copy_used_by_astdys", P)
    table("cases.csv", "case,local_day,observatory,name,status,evidence,first_printed_ut,change_hours,measured_change_hours,error_hours,positions,asteroids,others_with,others_quiet,others_against,others_neither,chi2_changed,chi2_printed,chi2_constant_offset,chi2_wrong_equinox,sun_height_printed,sun_height_corrected,asteroid_height_printed,asteroid_height_corrected,plate_log_agrees_with,plate_log_minus_printed_hours,plate_numbers_fit,arcsec_off_if_one_digit_of_the_place_is_wrong,witness", N)
    table("same_plate.csv", "case,number,observatory,publication,printed_ut,change_hours,printed_ra,printed_dec,arcsec_off_at_printed_time", S); counted = {i: KIND[v["kind"]][0] for v in ev for i in v["rows"]}
    table("one_asteroid.csv", "observatory,number,first_printed_ut,positions,change_hours,error_hours,chi2_changed,contradicted,counted_as", [[p.code[i], p.num[i], date(p.ut[i]), v["n"], round(v["s"] * 24, 3), round(v["es"] * 24, 3), round(v["fit"], 1), int(v["contradicted"]), counted.get(i, "")] for v in sorted(one, key=lambda v: (p.code[v["rows"][0]], p.ut[v["rows"][0]])) for i in v["rows"][:1]])
    k = [i for i, _ in pairs]; T = Tracks(p, k); s, es, c = best(T, np.arange(len(k)), len(k))
    table("published_twice.csv", "number,observatory,printed_ut,publication,other_printed_ut,other_publication,other_minus_printed_hours,change_found_hours,error_hours,arcsec_off_at_printed_time,arcsec_off_at_other_time,listed", [[p.num[i], p.code[i], field(i, 15, 32), str(p.ref[i]).strip(), field(o, 15, 32), str(p.ref[o]).strip(), round((p.ut[o] - p.ut[i]) * 24, 3), round(s[j] * 24, 3), round(es[j] * 24, 3), round(p.r[i], 1), round(p.r[o], 1), int(i in counted)] for j in np.argsort(p.ut[k]) for i, o in [pairs[j]]])
    H = {turn: collections.Counter(b for _, _, b in {(p.code[v["rows"][0]], p.night[v["rows"][0]], round(v["s"] * 240)) for v in y if v["es"] < .06 * HOUR and not v["contradicted"]}) for turn, (_, y) in R.items()}                 # nights per tenth of an hour
    table("changes.csv", "change_hours,nights,nights_by_chance", [[b / 10, H[0][b], round(np.mean([H[c][b] for c in TURNS[:-1]]), 2)] for b in range(-65, 66)])
    k = np.where((p.code == "086") & p.ok & (p.year > 1944) & (p.year < 1951))[0]; k = k[np.argsort(p.ut[k])]; T = Tracks(p, k); g = np.arange(-60, 61) * HOUR; s, es, c = refine(T, np.arange(len(k)), len(k), g[np.stack([np.hypot(*T(np.arange(len(k)), x)) for x in g], 1).argmin(1)])
    table("odessa.csv", "number,printed_ut,best_change_hours,error_hours,arcsec_off_at_printed_time,arcsec_off_after_best_change,arcsec_off_three_hours_earlier,listed", [[p.num[i], date(p.ut[i]), round(s[j] * 24, 2), round(es[j] * 24, 2), round(p.r[i], 1)] + [round(float(np.hypot(*(z[0] for z in T(np.array([j]), np.array([x]))))), 1) for x in (s[j], -.125)] + [int(i in counted)] for j, i in enumerate(k)])
    real = {i: v["s"] for v in ev for i in v["rows"]}; C = []                                                        # the same rules with the offsets turned
    for turn, (x, y) in R.items():
        V = classify(p, x, y, turn)[0] if turn else ev; F = [[v for v in V if v["kind"] == q] for q in "ABNDE"]; same = "" if not turn else sum(all(abs(real.get(i, 9) - v["s"]) < .1 * HOUR for i in v["rows"]) for f in F for v in f)
        C.append([turn] + [len(f) for f in F] + [sum(len(f) for f in F), same, len(y), sum(not v["contradicted"] for v in y)]); print(C[-1], flush=True)
    table("controls.csv", "offsets_turned_by," + ",".join(KIND[q][0].replace(" ", "_") for q in "ABNDE") + ",all_cases,of_them_with_the_same_change_as_in_the_real_search,one_asteroid_fits_some_changed_time,of_them_not_contradicted", C)
    json.dump(dict(positions=len(p.ut), computed=int(p.ok.sum()), off=int(p.off.sum()), asteroids=len(set(p.num[p.ok])), cases={KIND[k][0]: [sum(v["kind"] == k for v in ev), sum(len(v["rows"]) for v in ev if v["kind"] == k)] for k in KIND}, left_out=out), open(os.path.join(OUT, "counts.json"), "w"), indent=1); print(open(os.path.join(OUT, "counts.json")).read())
