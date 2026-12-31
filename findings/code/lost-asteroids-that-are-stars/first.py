"""Many lines of the archive carry another number or designation in columns 57 to 63: the object was once filed under that asteroid. If it has a number today: where did it stand, and how bright was it, when the star was measured? Reads stars.csv (search.py); asks the Minor Planet Center and JPL Horizons."""
import concurrent.futures as cf, json, urllib.parse
from search import *


def ask(ids):
    """which asteroid is that today? {designation: number or main designation}"""
    out = {}
    for q in range(0, len(ids), 100): r = subprocess.run(["curl", "-sS", "-m", "110", "--retry", "3", "-X", "GET", "-H", "Content-Type: application/json", "-d", json.dumps({"ids": ids[q:q + 100]}), "https://data.minorplanetcenter.net/api/query-identifier"], capture_output=True, text=True).stdout; out.update({i: v["permid"] or v["unpacked_primary_provisional_designation"] for i, v in json.loads(r).items() if v["found"]})
    return out


def horizons(key):
    """number|observatory|date (JD, UT) -> right ascension, declination, V"""
    n, code, t = key.split("|"); q = dict(format="text", COMMAND=f"'{n};'", OBJ_DATA="'NO'", MAKE_EPHEM="'YES'", EPHEM_TYPE="'OBSERVER'", CENTER=f"'{code}@399'", TLIST=f"'{t}'", TLIST_TYPE="'JD'", TIME_TYPE="'UT'", QUANTITIES="'1,9'", ANG_FORMAT="'DEG'", CSV_FORMAT="'YES'", CAL_FORMAT="'JD'")
    for k in range(6):
        try: c = urllib.request.urlopen("https://ssd.jpl.nasa.gov/api/horizons.api?" + urllib.parse.urlencode(q, safe="'"), timeout=100).read().decode().split("$$SOE")[1].split("$$EOE")[0].strip().split(","); return [float(x) if x.strip() not in ("", "n.a.") else None for x in c[3:6]]
        except Exception as e: err = e; time.sleep(5 * (k + 1))
    raise RuntimeError(key) from err


if __name__ == "__main__":
    p = Lines(lost_lines()); by = collections.defaultdict(list); [by[unpack(d)].append(i) for i, d in enumerate(p.name)]; named = [r for r in csv.DictReader(open(os.path.join(OUT, "stars.csv"))) if float(r["probability"]) >= .9]; old = {}
    for r in named:
        for i in by[r["lost_object"]]:
            c = p.line[i][56:63]                                                                                    # columns 57 to 63: number or designation under which the line was filed before; other notes stand there, too
            if re.fullmatch(r"\d{5}  |[A-Z]\d\d[A-Z]\w\d[A-Z]|PLS\d{4}|T[123]S\d{4}", c) and c[:5] != "00000": old.setdefault(r["lost_object"], str(int(c[:5])) if c[:5].isdigit() else unpack(c))
    today = ask(sorted({x for x in old.values() if not x.isdigit()})); rows = []
    for r in named:
        d = r["lost_object"]; n = old.get(d); n = n and (n if n.isdigit() else today.get(n))
        if n and n.isdigit(): i = next(i for i in by[d] if p.line[i][15:32].strip() == r["date"] and p.line[i][32:44].strip() == r["ra"]); rows.append((r, i, n, f"{n}|{p.code[i]}|{p.ut[i]:.6f}"))
    f = path("first.json"); H = json.load(open(f)) if os.path.exists(f) else {}; todo = [k for _, _, _, k in rows if k not in H]
    with cf.ThreadPoolExecutor(4) as pool: H.update(zip(todo, pool.map(horizons, todo)))
    json.dump(H, open(f, "w")); out = []
    near = collections.defaultdict(list); [near[r["observatory"]].append((int(r["date"][:4]), float(r["star_g"]), r["lost_object"])) for r in named]
    for r, i, n, k in rows:
        a, d, v = H[k]; v = round(v, 1); x = [np.array([np.cos(np.radians(e)) * np.cos(np.radians(b)), np.cos(np.radians(e)) * np.sin(np.radians(b)), np.sin(np.radians(e))]) for b, e in ((a, d), (p.ra[i], p.de[i]))]; g = float(r["star_g"])
        other = [abs(h - v) < 1.05 for y, h, o in near[r["observatory"]] if abs(y - int(r["date"][:4])) <= 10 and o != r["lost_object"]] or [abs(float(q["star_g"]) - v) < 1.05 for q in named]            # would the star of another named object of the observatory, from the same ten years before and after, be within a magnitude, too?
        out.append((r["lost_object"], old[r["lost_object"]], n, r["observatory"], r["date"], "%.1f" % (np.degrees(np.arccos(min(1., x[0] @ x[1]))) * 60), "%.1f" % v, r["star_g"], int(abs(g - v) < 1.05), "%.2f" % np.mean(other)))
    table("filed_under.csv", "lost_object,filed_under,that_is_today,observatory,date,arcmin_from_that_asteroid,its_magnitude_v,star_g,within_one_magnitude,by_chance", out)
    for t, q in (("all", out), ("nearer than one degree", [o for o in out if float(o[5]) < 60])): print(t, len(q), "; median distance %.0f arcmin; star within one magnitude of the asteroid: %d, by chance %.0f" % (np.median([float(o[5]) for o in q]), sum(o[8] for o in q), sum(float(o[9]) for o in q)))
