"""Downloads everything (about 13 GB pass through, 1 GB stays). Read for this entry on 2026-12-29 (positions of numbered asteroids, DE440) and 2026-12-31 (all else)."""
import json, os, re, subprocess, sys, time, urllib.parse, urllib.request
HERE = os.path.dirname(os.path.abspath(__file__)); DATA = os.environ.get("DATA", os.path.join(HERE, "data")); path = lambda n: os.path.join(DATA, n)
MPC, JPL, API = "https://www.minorplanetcenter.net/iau/", "https://ssd-api.jpl.nasa.gov/sbdb_query.api?", "https://data.minorplanetcenter.net/api/query-identifier"
PLATE_LISTS = {"012": ["ROB033"], "029": ["HAM034"], "033": ["TAU134"], "071": ["ROZ050", "ROZ200"], "095": ["CRI017A", "CRI017B", "CRI040A", "CRI040B"], "413": ["SID124"], "261": ["PAL122"], "675": ["PAL122", "PAL122C", "PAL122V"], "809": ["ESO040", "ESO100"]}
P = "0123456789ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz"


def get(name, url):
    if not os.path.exists(path(name)): open(path(name), "wb").write(urllib.request.urlopen(url, timeout=1800).read())
    print(name, os.path.getsize(path(name)), "bytes", flush=True)


def unpack(d):
    """J67F00A -> 1967 FA, PLS4505 -> 4505 P-L"""
    if d[:3] in ("PLS", "T1S", "T2S", "T3S"): return "%d %s" % (int(d[3:]), {"PLS": "P-L", "T1S": "T-1", "T2S": "T-2", "T3S": "T-3"}[d[:3]])
    n = P.index(d[4]) * 10 + int(d[5]); return "%d %s%s%s" % (P.index(d[0]) * 100 + int(d[1:3]), d[3], d[6], n or "")


def unnumbered():
    """standard input: the archive of asteroids without a number. Keeps the positions before 1993 of every designation that has none after 1992."""
    keep = lambda L: L and max(l[15:19] for l in L) < b"1993" and out.writelines(L); cur, L = None, []; n = 0
    with open(path("lost.txt.part"), "wb") as out:
        for l in sys.stdin.buffer:
            n += 1
            if l[5:12] != cur: keep(L); cur, L = l[5:12], []
            L.append(l)
        keep(L)
    os.rename(path("lost.txt.part"), path("lost.txt")); print(n, "lines read")


def ask(ids):
    """what the Minor Planet Center says today about designations: {id: today's number or main designation}"""
    out = {}
    for q in range(0, len(ids), 100):
        for k in range(5):
            r = subprocess.run(["curl", "-sS", "-m", "110", "-X", "GET", "-H", "Content-Type: application/json", "-d", json.dumps({"ids": ids[q:q + 100]}), API], capture_output=True, text=True).stdout
            try: out.update({i: dict(number=v["permid"], main=v["unpacked_primary_provisional_designation"]) for i, v in json.loads(r).items() if v["found"]}); break
            except Exception: time.sleep(4)
    return out


if __name__ == "__main__":
    if sys.argv[1:] == ["unnumbered"]: unnumbered(); raise SystemExit
    os.makedirs(DATA, exist_ok=True); sh = lambda c: subprocess.run(c, shell=True, check=True)
    # the archive of 3 June 2026: numbered asteroids (only positions before 1993 are kept) and asteroids without a number (25,956,436 lines)
    f = path("old_positions.txt"); os.path.exists(f) or sh(f"curl -s --retry 3 {MPC}ECS/MPCAT-OBS/NumObs.txt.gz | zcat | LC_ALL=C grep -aE '^.{{15}}(1[0-8][0-9][0-9]|19[0-8][0-9]|199[0-2]) ' > {f}.part && mv {f}.part {f}")
    os.path.exists(path("lost.txt")) or sh(f"curl -s --retry 3 {MPC}ECS/MPCAT-OBS/UnnObs.txt.gz | zcat | DATA='{DATA}' {sys.executable} '{os.path.abspath(__file__)}' unnumbered")
    get("ObsCodes.html", MPC + "lists/ObsCodes.html"); get("de440.bsp", "https://ssd.jpl.nasa.gov/ftp/eph/planets/bsp/de440.bsp")
    q = {"sb-kind": "a", "full-prec": "true"}
    get("orbits.json", JPL + urllib.parse.urlencode({**q, "fields": "pdes,name,epoch,e,a,i,om,w,ma,H,G", "sb-ns": "n"})); get("orbits_unn.json", JPL + urllib.parse.urlencode({**q, "fields": "pdes,name,epoch,e,a,i,om,w,ma,H,G,condition_code,data_arc,first_obs,last_obs", "sb-ns": "u"}))
    # lists of photographic plates: Wide-Field Plate Database (Tsvetkov et al.) at the GAVO data centre, telescopes of some of the observatories
    get("wfpdb.csv", "https://dc.g-vo.org/tap/sync?" + urllib.parse.urlencode(dict(REQUEST="doQuery", LANG="ADQL", FORMAT="csv", MAXREC="200000", QUERY="SELECT instr_id, wfpdbid, raj2000, dej2000, epoch, exptime, object FROM wfpdb.main WHERE instr_id IN ('" + "','".join(i for v in PLATE_LISTS.values() for i in v) + "')")))
    # today's state of every lost designation, and of the name under which it was first reported (columns 57 to 63 of the line)
    if not os.path.exists(path("today.json")):
        L = [l.rstrip("\n") for l in open(path("lost.txt"), encoding="latin1")]; D = {l[5:12].strip(): unpack(l[5:12]) for l in L}; T = ask(sorted(set(D.values()))); old = {}
        for l in L:
            if re.fullmatch(r"\d{5}  |[A-Z]\d\d[A-Z]\w\d[A-Z]|PLS\d{4}|T[123]S\d{4}", l[56:63]) and l[56:61] != "00000": old.setdefault(l[5:12].strip(), str(int(l[56:61])) if l[56:61].isdigit() else unpack(l[56:63]))
        N = ask(sorted({v for v in old.values() if not v.isdigit()})); json.dump(dict(lost={d: T.get(n) for d, n in D.items()}, first_name=old, first_name_today={k: v["number"] or v["main"] for k, v in N.items()}), open(path("today.json"), "w"))
    print("done")
