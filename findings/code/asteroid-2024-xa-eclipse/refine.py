from read import *
from urllib.parse import urlencode
from pathlib import Path
import requests, time, sys


def load():
    x = pd.read_csv("scan.csv")
    y = x[
        (x.proj > 6000)
        & (x.proj < 1500000)
        & ((x.limit + 0.00932 * x.proj < 8500) | (x.des == "2012 XE54"))
    ].copy()
    if "2012 XE54" not in set(y.des):
        y.loc[len(x) + 1, ["idx", "des", "jd"]] = [
            int(d[d.des == "2012 XE54"].index[0]),
            "2012 XE54",
            2456272.54,
        ]
    return y


def fetch(q):
    t = float(q.jd)
    par = dict(
        format="json",
        COMMAND="'DES=" + str(q.des) + ";'",
        OBJ_DATA="'NO'",
        MAKE_EPHEM="'YES'",
        EPHEM_TYPE="'VECTORS'",
        CENTER="'500@399'",
        START_TIME="'JD%.8f'" % (t - 0.125),
        STOP_TIME="'JD%.8f'" % (t + 0.125),
        STEP_SIZE="'2 m'",
        VEC_TABLE="'2'",
        VEC_CORR="'NONE'",
        OUT_UNITS="'KM-S'",
        CSV_FORMAT="'YES'",
        REF_PLANE="'FRAME'",
    )
    url = "https://ssd.jpl.nasa.gov/api/horizons.api?" + urlencode(par)
    p = Path("raw") / str(int(q.idx))
    if not p.exists():
        u = requests.get(url, timeout=25)
        if u.ok and "$$SOE" in u.text:
            p.write_bytes(u.content)
            with open("vurls", "a") as f:
                print(p, url, file=f)
        else:
            print("fail", q.des, u.status_code, u.text[:100], flush=True)
    r = Path(q.des.replace(" ", "") + ".rwo")
    if not r.exists():
        url = (
            "https://neo.ssa.esa.int/PSDB-portlet/download?file="
            + r.name
            + "&tab=observations&fileType=RWO"
        )
        u = requests.get(url, timeout=25)
        if u.ok and "END_OF_HEADER" in u.text:
            r.write_bytes(u.content)
            with open("rurls", "a") as f:
                print(r, url, file=f)
    print(q.des, p.exists(), r.exists(), flush=True)


if __name__ == "__main__":
    Path("raw").mkdir(exist_ok=True)
    for q in load().sort_values("jd", ascending=False).itertuples():
        try:
            fetch(q)
            time.sleep(1)
        except Exception as e:
            print(str(e)[:155])
