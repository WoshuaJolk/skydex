import pandas as pd, numpy as np, re, requests, json
from pathlib import Path
from urllib.parse import urlencode
from astropy.time import Time
import datetime as dt

d = pd.read_csv("eclipses.csv")
obs = []
uc = []
for a in d.itertuples():
    p = Path(a.des.replace(" ", "") + ".rwo")
    b = []
    for line in p.read_text(errors="ignore").splitlines():
        m = re.search(r"\bO\s+\S+\s+\d?\s*(19\d\d|20\d\d)\s+(\d+)\s+(\d+\.\d+)", line)
        if not m:
            continue
        y, t, v = m.groups()
        if float(v) < 1:
            continue
        tm = dt.datetime(int(y), int(t), 1) + dt.timedelta(days=float(v) - 1)
        dt1 = (tm - pd.Timestamp(a.time)).total_seconds()
        if abs(dt1) > 86400:
            continue
        b.append(round(dt1, 3))
        obs.append(
            (a.idx, a.des, str(tm), dt1, line[159:165].strip(), line[183:186].strip())
        )
    arr = np.array(b)
    if a.start == a.start:
        x = (pd.Timestamp(a.start) - pd.Timestamp(a.time)).total_seconds()
        z = x + a.total_s
        print(
            a.des,
            len(b),
            sum((arr > x) & (arr < z)),
            round(np.min(x - arr[arr < x]), 1) if any(arr < x) else "-",
            round(np.min(arr[arr > z] - z), 1) if any(arr > z) else "-",
            flush=True,
        )
pd.DataFrame(obs, columns="idx des time delta_s mag_code site".split()).to_csv(
    "observations.csv", index=False
)
Path("uncert").mkdir(exist_ok=True)
for a in d.itertuples():
    p = Path("uncert") / str(a.idx)
    ts = np.array([a.jd_tdb - 1 / 24, a.jd_tdb, a.jd_tdb + 1 / 24])
    args = dict(
        format="json",
        COMMAND="'DES=" + a.des + ";'",
        OBJ_DATA="'NO'",
        CENTER="'500@399'",
        TLIST='"'
        + ",".join("%.10f" % jd for jd in Time(ts, format="jd", scale="tdb").utc.jd)
        + '"',
        QUANTITIES="'1,9,20,37'",
        CSV_FORMAT="'YES'",
        TIME_DIGITS="'FRACSEC'",
        ANG_FORMAT="'DEG'",
        EXTRA_PREC="'YES'",
    )
    if not p.exists():
        try:
            u = "https://ssd.jpl.nasa.gov/api/horizons.api?" + urlencode(args)
            r = requests.get(u, timeout=18)
            r.raise_for_status()
            if "$$SOE" not in r.text:
                continue
            p.write_bytes(r.content)
            with open("uurls", "a") as f:
                print(p, u, file=f)
        except Exception:
            continue
    raw = (
        json.load(open(p))["result"]
        .split("$$SOE")[1]
        .split("$$EOE")[0]
        .strip()
        .splitlines()
    )
    for i, line in enumerate(raw):
        uc.append([a.idx, a.des, i - 1] + [q.strip() for q in line.split(",")[3:-1]])
pd.DataFrame(
    uc, columns="idx des hrs ra dec mag sb range rate major minor theta area".split()
).to_csv("uncertainty.csv", index=False)
