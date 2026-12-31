"""Checks what search.py found with JPL Horizons, Gaia and the live database of the Minor Planet Center, and writes the tables of this folder. See RULES.md."""
import concurrent.futures as cf, csv, statistics, urllib.parse, urllib.request
from search import *
from fetch import PLATE_LISTS
OUT = os.environ.get("OUT", HERE); CODES = {l[:3]: l[30:].strip() for l in re.sub(r"<[^>]*>", "", open(path("ObsCodes.html"), encoding="utf8", errors="replace").read()).split("\n")}
HALF = "half an exposure"; ORDER = ["one day", "one or two months", "ten or twenty days", "other date", "years", HALF, "precession over 50 years", "precession over 25 years", "right ascension off (Palomar)", "distorted plate (Caussols)", "as printed"]
WHY = {"place": "place", "other night": "another night fits too", "same plate": "another lost object of the plate needs the same change", "first name": "first reported as this asteroid", "measured twice": "same measurement in the archive under this asteroid", "plate": "known asteroids of the plate are off in the same way"}


NOTES = {"J55L00D": "the archive has (1443) from Johannesburg (078) at 1950 06 13.84924, 5 arcsec from this place", "J70E03V": "the observatory measured (96) at exactly 1970 03 31.81667, 8 degrees away; as printed it stands 14 arcsec from the computed place",
         "J70P01D": "(1151), filed at the same time, fits a day later, too (149 and 2 arcsec off)", "J54W00M": "three of the four known asteroids of that night, coarsely printed, fit better a day later, too", "J54W00N": "three of the four known asteroids of that night, coarsely printed, fit better a day later, too",
         "J88P03W": "noted three magnitudes fainter than the asteroid", "J92Q02X": "ends of the trails on two plates; the printed times are those of the start and the end of the exposure minus half of it; the known asteroids of the plates are off in the same way"}


def table(name, rows):
    """rows = list of dictionaries with the same keys"""
    with open(os.path.join(OUT, name), "w", newline="") as f: w = csv.DictWriter(f, list(rows[0]), lineterminator="\n"); w.writeheader(); w.writerows(rows)


def cached(name, keys, ask):
    """answers of a web service, kept in work/name"""
    f = wpath(name); H = json.load(open(f)) if os.path.exists(f) else {}; todo = [k for k in keys if k not in H]

    def one(k):
        for q in range(6):
            try: return ask(k)
            except Exception as e: err = e; time.sleep(5 * (q + 1))
        raise RuntimeError(k) from err
    with cf.ThreadPoolExecutor(4) as pool: H.update(zip(todo, pool.map(one, todo)))
    json.dump(H, open(f, "w")); return H


web = lambda url, **q: urllib.request.urlopen(url + urllib.parse.urlencode(q, safe="'"), timeout=100).read().decode()


def horizons(key):
    """asteroid|observatory|dates (UT) -> right ascension, declination, V, 3-sigma errors of the place"""
    n, code, T = key.split("|"); t = web("https://ssd.jpl.nasa.gov/api/horizons.api?", format="text", COMMAND=f"'{n};'" if n.isdigit() else f"'DES={n};'", OBJ_DATA="'NO'", MAKE_EPHEM="'YES'", EPHEM_TYPE="'OBSERVER'", CENTER=f"'{code}@399'", TLIST=f"'{T}'", TLIST_TYPE="'JD'", TIME_TYPE="'UT'", QUANTITIES="'1,9,36'", ANG_FORMAT="'DEG'", EXTRA_PREC="'YES'", CSV_FORMAT="'YES'", CAL_FORMAT="'JD'")
    f = lambda x: float(x) if x.strip() not in ("", "n.a.") else None; return [[f(c[k]) for k in (3, 4, 5, 7, 8)] for c in (l.split(",") for l in t.split("$$SOE")[1].split("$$EOE")[0].strip().split("\n"))]


def orbit(n): o = json.loads(web("https://ssd-api.jpl.nasa.gov/sbdb.api?", sstr=n)); return [o["object"]["fullname"].strip(), o["object"]["orbit_class"]["name"], o["orbit"]["first_obs"]]


def live(d):
    """the lines that the Minor Planet Center gives for a designation today"""
    r = subprocess.run(["curl", "-sS", "-m", "90", "-X", "GET", "-H", "Content-Type: application/json", "-d", json.dumps(dict(desigs=[unpack(d)], output_format=["OBS80"])), "https://data.minorplanetcenter.net/api/get-obs"], capture_output=True, text=True).stdout
    return [l.rstrip() for l in json.loads(r)[0]["OBS80"].split("\n") if l.strip()]


def stars(rows):
    """rows = positions; for each the nearest Gaia DR3 star brighter than G = 18 in the year of the measurement: [arcsec, G]. One question to the GAVO data centre (TAP with an uploaded table), kept in work/stars.json"""
    f = wpath("stars.json"); keys = ["%.6f|%.6f|%d" % (p.ra[i], p.de[i], p.year[i]) for i in rows]; H = json.load(open(f)) if os.path.exists(f) else {}
    if not set(keys) <= set(H):
        t = "".join("<TR><TD>%d</TD><TD>%s</TD><TD>%s</TD></TR>" % (n, *k.split("|")[:2]) for n, k in enumerate(keys)); b = "gaia-lost-asteroids"; H = {k: [999., 99.] for k in keys}
        vo = '<?xml version="1.0"?><VOTABLE version="1.3" xmlns="http://www.ivoa.net/xml/VOTable/v1.3"><RESOURCE><TABLE name="t"><FIELD name="id" datatype="int"/><FIELD name="ra" datatype="double"/><FIELD name="de" datatype="double"/><DATA><TABLEDATA>' + t + "</TABLEDATA></DATA></TABLE></RESOURCE></VOTABLE>"
        q = "SELECT t.id, g.ra, g.dec, g.pmra, g.pmdec, g.phot_g_mean_mag FROM tap_upload.t AS t JOIN gaia.dr3lite AS g ON 1 = CONTAINS(POINT(g.ra, g.dec), CIRCLE(t.ra, t.de, 0.01))"
        body = "".join('--%s\r\nContent-Disposition: form-data; name="%s"\r\n\r\n%s\r\n' % (b, n, v) for n, v in (("REQUEST", "doQuery"), ("LANG", "ADQL"), ("FORMAT", "csv"), ("MAXREC", "100000"), ("UPLOAD", "t,param:up"), ("QUERY", q))) + '--%s\r\nContent-Disposition: form-data; name="up"; filename="t.xml"\r\nContent-Type: application/x-votable+xml\r\n\r\n%s\r\n--%s--\r\n' % (b, vo, b)
        r = urllib.request.urlopen(urllib.request.Request("https://dc.g-vo.org/tap/sync", body.encode(), {"Content-Type": "multipart/form-data; boundary=" + b}), timeout=280).read().decode()
        for x in list(csv.reader(r.split("\n")))[1:]:
            if x and float(x[5] or 99) < 18: n, x, z, u, v, g = (float(c or 0) for c in x); k = keys[int(n)]; a, d, y = map(float, k.split("|")); c = (y + .5 - 2016) / 3.6e6; H[k] = min(H[k], [float(degrees_apart(x + u * c / np.cos(np.radians(z)), z + v * c, a, d)) * 3600, g])
        json.dump(H, open(f, "w"))
    return dict(zip(rows, (H[k] for k in keys)))


def sky(i, ut):
    """heights of the place and of the Moon above the horizon, distance between them (degrees), and how much of the Moon is lit (percent)"""
    t = tt(np.array([ut])); x = p.site[i]; th = np.radians(sidereal(ut) + x[0]); g = 6378.137 / AU; me = body(3, 399, t) + g * np.array([[x[1] * np.cos(th), x[1] * np.sin(th), x[2]]]); a, d = np.radians(p.ra[i]), np.radians(p.de[i]); v = [np.array([np.cos(d) * np.cos(a), np.cos(d) * np.sin(a), np.sin(d)])] + [(z / np.linalg.norm(z))[0] for z in (body(3, 301, t) - me, body(0, 10, t) - body(0, 3, t) - me)]; h = []
    for w in v[:2]: al, de = precess(np.degrees(np.arctan2(w[1], w[0])), np.degrees(np.arcsin(w[2])), 2000, 2000 + (ut - 2451545) / 365.25); la, de = np.arctan2(x[2], x[1] * .99330562), np.radians(de); h.append(np.degrees(np.arcsin(np.sin(la) * np.sin(de) + np.cos(la) * np.cos(de) * np.cos(th - np.radians(al)))))
    return ["%.0f" % z for z in (*h, np.degrees(np.arccos(v[0] @ v[1])), 50 * (1 - v[1] @ v[2]))]


LISTS = collections.defaultdict(list)
for r in csv.DictReader(open(path("wfpdb.csv"))):
    if r["epoch"] and r["raj2000"] and r["dej2000"]: b = 2451545 + (float(r["epoch"]) - 2000) * 365.25; LISTS[r["instr_id"]].append((b, b + float(r["exptime"] or 0) / 86400, float(r["raj2000"]), float(r["dej2000"]), r["wfpdbid"]))


def plates(rows, days):
    """plates in the observatory's own list that were exposed at the time of one of the positions (give or take 15 minutes) after days are added, with the centre within 5 degrees:
    {position: (minutes from the start, middle or end of the exposure, plate)}"""
    out = {}
    for i in rows:
        k = [(min(abs(p.ut[i] + days - z) for z in (x[0], (x[0] + x[1]) / 2, x[1])) * 1440, x[4]) for name in PLATE_LISTS.get(p.code[i], []) for x in LISTS[name] if x[0] - 15 / 1440 <= p.ut[i] + days <= x[1] + 15 / 1440 and degrees_apart(x[2], x[3], p.ra[i], p.de[i]) < 5]
        if k: out[i] = min(k)
    return out


def half_exposure(d, c):
    """Are the times those of the start or the end of the exposure in the plate list, minus half of the exposure, and does the object fit much better if that is added? Days to add to every position, or None"""
    h = []
    for i in p.of[d]:
        k = [(x[1] - x[0]) / 2 for name in PLATE_LISTS.get(p.code[i], []) for x in LISTS[name] if degrees_apart(x[2], x[3], p.ra[i], p.de[i]) < 5 and min(abs(p.ut[i] + (x[1] - x[0]) / 2 - z) for z in x[:2]) < 1 / 1440]
        if not k: return None
        h.append(max(k))
    old, new = (np.median([np.hypot(*o[0]) for o, V in exact([([i], c["asteroid"], z, 0., 0.) for i, z in zip(p.of[d], s)])]) for s in ([0.] * len(h), h)); return h if old > 5 and new < old / 3 else None


def stamp(t): y, m, d = calendar(t + 1e-9); return "%d %02d %08.5f" % (y, m, d)


if __name__ == "__main__":
    J = json.load(open(wpath("found.json"))); F = {**J["found"], **J["doubt"]}; label = lambda n: str(n) if n < UNN else J["names"][str(n)]; T0 = json.load(open(path("today.json"))); keys = collections.defaultdict(set)
    for d, c in F.items():
        h = half_exposure(d, c) if c["group"] == "as printed" else None; c["add"] = h or [c["days"]] * len(p.of[d])
        if h: c["group"] = HALF
        for i, s in zip(p.of[d], c["add"]): keys[label(c["asteroid"]), str(p.code[i])] |= {"%.6f" % (p.ut[i] + z) for z in (0, s)}
    H = {}
    for k, v in cached("horizons.json", ["|".join([*k, " ".join(sorted(v)[q:q + 30])]) for k, v in sorted(keys.items()) for q in range(0, len(v), 30)], horizons).items(): n, code, T = k.split("|"); H.update({(n, code, t): x for t, x in zip(T.split(), v)})
    B = cached("orbit.json", sorted({label(c["asteroid"]) for c in F.values()}), orbit); L = cached("live.json", sorted(F), live); G = stars([i for d in F for i in p.of[d]]); objects, rows = [], []
    for d, c in sorted(F.items(), key=lambda x: (ORDER.index(x[1]["group"]), p.ut[p.of[x[0]][0]])):
        n, R, i0, v = label(c["asteroid"]), [], p.first[c["best"]], p.of[d]; s0 = c["add"][v.index(i0)]; why = "" if d in J["found"] and c["complete"] else c.get("doubt", "only some of the positions fit")
        for i, x, s in zip(v, c["positions"], c["add"]):
            l = str(p.line[i]); a, e = precess(p.ra[i], p.de[i], *EPOCHS[c["years"]]) if c["years"] else (p.ra[i], p.de[i]); q0, q = (H[n, str(p.code[i]), "%.6f" % (p.ut[i] + z)] for z in (0, s)); sep = lambda q, a, e: "%.1f" % (degrees_apart(q[0], q[1], a, e) * 3600)
            R.append(dict(lost_object=unpack(d), asteroid=n, counted=int(not why), fits=int(x["fits"]), printed_date=l[15:32].strip(), corrected_date=stamp(p.ut[i] + s) if s else "", printed_ra=l[32:44].strip(), printed_dec=l[44:56].strip(), corrected_ra="%.6f" % a if c["years"] else "", corrected_dec="%.6f" % e if c["years"] else "", noted_magnitude=l[65:70].strip(), observatory=l[77:80], publication=l[72:77].strip(),
                          horizons_ra="%.6f" % q[0], horizons_dec="%.6f" % q[1], horizons_v=q[2], horizons_3sigma="%.1f" % np.hypot(q[3] or 0, q[4] or 0), arcsec_off_as_printed=sep(q0, p.ra[i], p.de[i]), arcsec_off_corrected=sep(q, a, e), star_brighter_than_18_within_3_arcsec=int(G[i][0] < 3)))
        rows += R; fit = [r for r in R if r["fits"]]; f = lambda k: [float(r[k]) for r in fit]; full, kind, begin = B[n]; y, m, day = ([int(x) if x.isdigit() else 1 for x in begin.split("-")] + [1, 1])[:3]; early = (jd(y, m, float(day)) - min(p.ut[i] + s for i, r, s in zip(v, R, c["add"]) if r["fits"])) / 365.25; dv = [r["horizons_v"] - float(r["noted_magnitude"]) for r in fit if r["noted_magnitude"]]; new = plates(v, c["days"]) if c["days"] else {}
        objects.append(dict(lost_object=unpack(d), asteroid=n, name=NAME[int(n)] if n.isdigit() else "", orbit_class=kind, what_is_wrong=c["group"], days_to_add="%g" % round(c["days"], 2) if c["days"] else "", minutes_to_add=" and ".join("%.0f" % (z * 1440) for z in sorted(set(np.round(c["add"], 5)), reverse=True)) if c["group"] == HALF else "", precession_to_apply="%d to %d" % EPOCHS[c["years"]] if c["years"] else "", observatory=str(p.code[i0]), observatory_name=CODES[p.code[i0]],
                            printed_date=str(p.line[i0][15:32]).strip(), corrected_date=stamp(p.ut[i0] + s0) if s0 else "", positions=len(R), of_them_fit=len(fit), nights=len({p.night[i] for i in v}), arcsec_off_as_printed="%.1f" % statistics.median(f("arcsec_off_as_printed")), arcsec_off_corrected="%.1f" % statistics.median(f("arcsec_off_corrected")), further_minutes_that_would_fit_best="%.0f" % c["minutes"][0] if "plate" not in c["why"] and c["group"] != HALF else "", error_of_these_minutes="%.0f" % c["minutes"][1] if "plate" not in c["why"] and c["group"] != HALF else "",
                            magnitude_minus_noted="%.1f" % statistics.median(dv) if dv else "", evidence="; ".join(WHY[w] for w in c["why"]) if not c.get("doubt") else "", expected_by_chance="%.0e" % c["E"], other_matches_below_001=len(c.get("rivals", [])) or "", lost_objects_with_the_same_change=" + ".join(unpack(m) for m in c["mates"]), known_asteroids_right_at_the_corrected_time=c["witness"] or "",
                            plate_list_at_the_printed_time=" + ".join(sorted({z[1] for z in plates(v, 0.).values()})), plate_list_at_the_corrected_time=" + ".join(sorted({z[1] for z in new.values()})), minutes_from_start_middle_or_end_of_the_exposure="%.1f" % max(z[0] for z in new.values()) if new else "", known_asteroids_of_the_plate=c.get("known", ""), of_them_off_in_the_same_way=c.get("known_same", ""), arcsec_from_where_the_others_put_it="%.1f" % c["by_the_others"] if "by_the_others" in c else "",
                            **{k + q: z for q, u in (("_printed", 0), ("_corrected", c["days"])) for k, z in zip(("height", "moon_height", "moon_distance", "moon_percent_lit"), sky(i0, p.ut[i0] + u) if abs(c["days"]) > 1.5 else [""] * 4)}, first_reported_as=T0["first_name"].get(d, ""), that_is_today=p.named.get(d) or "", first_position_used_by_jpl=begin, years_before_it="%.1f" % early if early > .01 else "", lines_unchanged_today=int(sorted(L[d]) == sorted(p.all[d])), note=NOTES.get(d, ""), why_not_counted=why))
    good = [{k: x for k, x in o.items() if k != "why_not_counted"} for o in objects if not o["why_not_counted"]]; table("objects.csv", good); table("not_counted.csv", [o for o in objects if o["why_not_counted"]]); table("positions.csv", rows)
    # the plates with wrong places: errors of known asteroids and of the lost objects found on them (computed place minus printed one, arcsec east and north), against the place on the plate (degrees east and north)
    P = []
    for code, t in sorted({(str(p.code[p.first[u]]), round(p.ut[p.first[u]], 3)) for c in F.values() if "plate" in c["why"] for u in c["units"]}):
        U = [(d, c, u) for d, c in F.items() if "plate" in c["why"] for u in c["units"] if p.code[p.first[u]] == code and abs(p.ut[p.first[u]] - t) < 1e-3]; i0 = p.first[U[0][2]]; k = [j for j in known(code, p.ut[i0], .0004) if K_.r[j] < 400]; a0, d0 = np.median(K_.ra[k]), np.median(K_.de[k])
        P += [dict(observatory=code, date=str(p.line[i0][15:32]).strip(), asteroid=a, lost_object=l, degrees_east="%.3f" % (x / 3600), degrees_north="%.3f" % (y / 3600), arcsec_east="%.1f" % e, arcsec_north="%.1f" % n) for x, y, a, l, e, n in sorted([(*tangent(K_.ra[j], K_.de[j], a0, d0), int(K_.num[j]), "", -K_.X[j], -K_.Y[j]) for j in k] + [(*tangent(p.ra[p.first[u]], p.de[p.first[u]], a0, d0), label(c["asteroid"]), unpack(d), *np.mean(c["offsets"][str(u)], 0)) for d, c, u in U])]
    table("plates.csv", P); C = J["controls"]; table("controls.csv", [dict(what_is_wrong=g, found=C[0].get(g, 0), mean_of_20_control_skies="%.2f" % np.mean([c.get(g, 0) for c in C[1:]]), **{"sky_%d" % k: c.get(g, 0) for k, c in enumerate(C[1:], 1)}) for g in ORDER if "(" not in g and g != HALF])
    table("changes.csv", [dict(days_added=s, lost_objects=a, by_chance="%g" % b) for s, a, b in J["histogram"]]); table("linked.csv", [dict(lost_object=unpack(d), linked_by_the_minor_planet_center_to=v["today"], found_here=v["found"] or "") for d, v in sorted(J["linked"].items())])
    # how many of the redated objects would have a plate in the lists on another of the dates tried?
    other = [np.mean([bool(plates(p.of[d], s)) for s in tried(c["best"]) if abs(s - c["days"]) > .01]) for d, c in F.items() if c["complete"] and c["days"] and p.code[p.first[c["best"]]] in PLATE_LISTS]
    json.dump(dict(J["counts"], redated_objects_with_a_plate_list=len(other), with_a_plate_on_another_date_by_chance=round(float(sum(other)), 3), palomar_units=J["palomar"][0], palomar_units_by_chance=float(np.mean(J["palomar"][1:]))), open(os.path.join(OUT, "counts.json"), "w"), indent=1); print(len(good), "objects,", sum(r["counted"] for r in rows), "positions")
