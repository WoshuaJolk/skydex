"""Downloads everything (about 9.5 GB pass through, 0.6 GB stay). Read for this entry on 2026-12-29."""
import json, os, re, subprocess, urllib.parse, urllib.request
HERE = os.path.dirname(os.path.abspath(__file__)); DATA = os.environ.get("DATA", os.path.join(HERE, "data")); os.makedirs(DATA, exist_ok=True)
MPC, JPL, GAVO = "https://www.minorplanetcenter.net/iau/", "https://ssd-api.jpl.nasa.gov/sbdb_query.api", "https://dc.g-vo.org/tap/sync"


def get(name, url, data=None):
    f = os.path.join(DATA, name)
    if not os.path.exists(f):
        with urllib.request.urlopen(url, urllib.parse.urlencode(data).encode() if data else None, timeout=900) as r: open(f, "wb").write(r.read())
    print(name, os.path.getsize(f), "bytes")


if __name__ == "__main__":
    # the positions of numbered asteroids, file of 3 June 2026 (9,109,431,211 bytes); only observations before 1993 are kept
    f = os.path.join(DATA, "old_positions.txt")
    if not os.path.exists(f):
        subprocess.run(f"curl -s --retry 3 {MPC}ECS/MPCAT-OBS/NumObs.txt.gz | zcat | LC_ALL=C grep -aE '^.{{15}}(1[0-8][0-9][0-9]|19[0-8][0-9]|199[0-2]) ' > {f}.part && mv {f}.part {f}", shell=True, check=True)
    print("old_positions.txt", os.path.getsize(f), "bytes")
    get("ObsCodes.html", MPC + "lists/ObsCodes.html")
    get("orbits.json", JPL + "?" + urllib.parse.urlencode({"fields": "pdes,name,epoch,e,a,i,om,w,ma,H,G", "sb-kind": "a", "sb-ns": "n", "full-prec": "true"}))
    get("de440.bsp", "https://ssd.jpl.nasa.gov/ftp/eph/planets/bsp/de440.bsp")
    tap = lambda q: dict(REQUEST="doQuery", LANG="ADQL", FORMAT="csv", MAXREC=5000000, QUERY=q)
    get("wfpdb.csv", GAVO, tap("SELECT instr_id, wfpdbid, raj2000, dej2000, epoch, time_problem, object, exptime FROM wfpdb.main WHERE instr_id IN ('BUC038','TOK016','TOK020')"))
    get("heidelberg.csv", GAVO, tap("SELECT plateid, object, centeralpha, centerdelta, starttime, endtime FROM lsw.plates"))
