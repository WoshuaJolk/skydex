import os
for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS", "NUMEXPR_NUM_THREADS"):
    os.environ[_v] = "1"
import io, time, datetime, warnings
warnings.simplefilter("ignore")
import numpy as np, pandas as pd, requests

W = "work/muse_1007nss"
HDR = {"User-Agent": "nss1007/1.0"}
TAPS = ["https://gea.esac.esa.int/tap-server/tap", "https://gaia.aip.de/tap"]

def load1():
    try:
        return float(open("/proc/loadavg").read().split()[0])
    except OSError:
        return float(os.getloadavg()[0])

def gate(tag=""):
    L = load1()
    while L >= 40:
        if L >= 48:
            raise RuntimeError(f"load {L:.1f} >=48 abort {tag}")
        print(f"load {L:.1f} >=40 waiting ({tag})", flush=True)
        time.sleep(15); L = load1()
    return L

class Logger:
    def __init__(self, path):
        self.path = path
        self.lines = open(path).read().splitlines() if os.path.exists(path) else []
    def __call__(self, s):
        line = f"{datetime.datetime.now(datetime.timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ')}\t{s}"
        self.lines.append(line); print(line, flush=True)
        with open(self.path, "a") as f: f.write(line + "\n")

def tap(q, log=None, timeout=300, tries=8):
    last = None
    for att in range(tries):
        gate("tap")
        try:
            r = requests.post(TAPS[0] + "/sync", data=dict(REQUEST="doQuery", LANG="ADQL", FORMAT="csv", QUERY=q), headers=HDR, timeout=timeout)
            if r.status_code != 200 or r.text.lstrip().startswith("<"):
                raise RuntimeError(f"http {r.status_code} {r.text[:160]!r}")
            return pd.read_csv(io.StringIO(r.text)), TAPS[0]
        except Exception as e:
            last = e
            if log: log(f"tap try att{att} fail {e!r:.200} q={q[:120]}")
            time.sleep(min(5 + 5 * att, 30))
    raise RuntimeError(repr(last)[:400])

def sep_as(ra1, dec1, ra2, dec2):
    ra1, dec1, ra2, dec2 = [np.radians(np.asarray(x, dtype=float)) for x in (ra1, dec1, ra2, dec2)]
    c = np.sin(dec1) * np.sin(dec2) + np.cos(dec1) * np.cos(dec2) * np.cos(ra1 - ra2)
    return np.degrees(np.arccos(np.clip(c, -1, 1))) * 3600.0

def pm_propagate(df, epoch=2026.87):
    df = df.copy()
    refo = pd.to_numeric(df.get("ref_epoch", 2017.5), errors="coerce").fillna(2017.5).values
    dt = epoch - refo
    pmra = pd.to_numeric(df.get("pmra", 0), errors="coerce").fillna(0).values
    pmdec = pd.to_numeric(df.get("pmdec", 0), errors="coerce").fillna(0).values
    df["ra_p"] = df.ra.values + (pmra * dt / 3.6e6) / np.cos(np.radians(df.dec.values))
    df["dec_p"] = df.dec.values + (pmdec * dt / 3.6e6)
    return df
