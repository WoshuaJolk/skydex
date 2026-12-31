"""Downloads what the search needs (about 10 GB pass through, 1 GB stays). Read for this entry on 2026-12-29 (orbits of numbered asteroids) and 2026-12-31 (the rest)."""
import csv, json, os, re, subprocess, urllib.parse, urllib.request
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); DATA = os.environ.get("DATA", os.path.join(HERE, "data")); os.makedirs(DATA, exist_ok=True); path = lambda n: os.path.join(DATA, n)
MPC, JPL = "https://www.minorplanetcenter.net/iau/", "https://ssd-api.jpl.nasa.gov/sbdb_query.api"
# right times of the archive's photographs: Owen Colegrove on Skydex (Palomar: days by Donal Hill, times by Thomas Coffy)
TIMES = "https://raw.githubusercontent.com/macrogrants/skydex/99a05ef89/findings/followups/seven-plate-cameras-wrong-times/code/supercosmos-times-a-day-off/"
EPOCH = 2461200.5


def get(name, url, tries=3):
    f = path(name)
    for k in range(tries):
        if os.path.exists(f): break
        try:
            with urllib.request.urlopen(urllib.request.Request(url, headers={"User-Agent": "asteroid-trails"}), timeout=1800) as r, open(f + ".part", "wb") as o:
                while b := r.read(1 << 20): o.write(b)
            os.rename(f + ".part", f)
        except OSError as e: print(name, e)
    print(name, os.path.getsize(f), "bytes", flush=True); return f


def orbits():
    """orbits.npz: every asteroid with a number, or with a brightness and observations over more than 700 days, that has an orbit for EPOCH. id = number, or 1e7 + place in the list"""
    if os.path.exists(path("orbits.npz")): return
    F = "pdes,name,epoch,e,a,i,om,w,ma,H,G,data_arc,first_obs"; R, N = [], []
    for kind, ns in (("numbered", "n"), ("unnumbered", "u")):
        cons = {} if ns == "n" else {"sb-cdata": json.dumps({"AND": ["data_arc|GE|700", "H|DF"]})}
        J = json.load(open(get("orbits_%s.json" % kind, JPL + "?" + urllib.parse.urlencode(dict({"fields": F, "sb-kind": "a", "sb-ns": ns, "full-prec": "true"}, **cons)))))["data"]; k = 0
        for r in J:
            if float(r[2]) != EPOCH: continue
            i = int(r[0]) if ns == "n" else 10 ** 7 + k; k += ns == "u"
            R.append([i] + [float(x) for x in r[3:9]] + [float(r[9] or 99), float(r[10] or .15)]); N.append((r[0], r[1] or "", (r[12] or "")[:10]))
        del J
    R = np.array(R); o = np.argsort(R[:, 0]); N = [N[i] for i in o]; np.savez(path("orbits.npz"), id=R[o, 0].astype("i8"), el=R[o, 1:], pdes=np.array([n[0] for n in N], "U16"), name=np.array([n[1] for n in N], "U24"), first=np.array([n[2] for n in N], "U10")); print(len(R), "orbits")


def plates():
    """plates.json: every photograph of the archive with its centre, the middle of the exposure (MJD, UT) and the length of the exposure (minutes)"""
    cen, lab, pid = {}, {}, {}
    for x in csv.DictReader(open(path("SurveyPlateListLatest.csv"), encoding="latin1")):                      # centres of the fields: list of the Space Telescope Science Institute
        c = float(x["RightAscension"]), float(x["Declination"]); m = re.match(r"^(S|XS|ER|IS|XJ|XP|XI)(\d+)", x["Region"])
        if m: cen.setdefault(("N" if m.group(1) in ("XJ", "XP", "XI") else "S", int(m.group(2))), c)
        lab[x["Survey"], x["plateLabel"]] = c; pid[x["plateID"].strip()] = c
    out = []
    for f, site in (("siding-spring", "SSO"), ("eso", "ESO"), ("palomar-first", "PAL"), ("palomar-second", "PAL")):
        for r in csv.DictReader(open(path(f + ".csv"))):
            p = int(r["plateID"]); s, n = p >> 16, p & 65535
            c = lab.get(("POSSI-E", "E" + r["plate"])) if f == "palomar-first" else cen.get(("N" if s in (6, 7, 8) else "S", n)) or pid.get(r.get("stsci_plate"))
            if c: out.append(dict(plate=p, survey=s, field=n, number=r["plate"], ra=round(c[0], 4), de=round(c[1], 4), mjd=float(r["right_mjd"] or r["archive_mjd"]), known=bool(r["right_mjd"]), exp=float(r["exposure_minutes"]), site=site))
    json.dump(out, open(path("plates.json"), "w")); print(len(out), "photographs")


if __name__ == "__main__":
    get("de440.bsp", "https://ssd.jpl.nasa.gov/ftp/eph/planets/bsp/de440.bsp"); get("SurveyPlateListLatest.csv", "https://outerspace.stsci.edu/download/attachments/176435492/SurveyPlateListLatest.csv")
    for f in ("siding-spring", "eso", "palomar-first", "palomar-second"): get(f + ".csv", TIMES + f + ".csv")
    get("MPCORB.DAT.gz", MPC + "MPCORB/MPCORB.DAT.gz"); orbits(); plates()
    # the archive of the Minor Planet Center (June 2026): every position of a numbered asteroid before 1993, and from 1993 to 2002 those of the observatories whose photographs or scans these are
    f = path("mpc_numbered.txt"); late = "(199[3-9]|200[0-2]) .*(260|261|413|675|809|691|095|033|010)$"
    if not os.path.exists(f): subprocess.run(f"curl -s --retry 3 {MPC}ECS/MPCAT-OBS/NumObs.txt.gz | zcat | LC_ALL=C grep -aE '^.{{15}}((1[0-8][0-9][0-9]|19[0-8][0-9]|199[0-2]) |{late})' > {f}.part && mv {f}.part {f}", shell=True, check=True)
    print("mpc_numbered.txt", os.path.getsize(f), "bytes")
