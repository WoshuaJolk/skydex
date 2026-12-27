"""Download the public TESS cutouts (TESScut, MAST) and Gaia DR4 epoch velocities (ESA).

Usage: python 1_download.py [WORK_FOLDER]
"""
import io, os, time, zipfile
from concurrent.futures import ThreadPoolExecutor
import requests
from common import RA, DEC, GAIA_ID, WORK

TESSCUT = "https://mast.stsci.edu/tesscut/api/v0.1"
SECTORS = (3, 4, 30, 97, 105, 106)         # every sector with public images on 25 December 2026


def tess(sector):
    out = os.path.join(WORK, "tess", f"s{sector:04d}")
    os.makedirs(out, exist_ok=True)
    if any(n.endswith(".fits") for n in os.listdir(out)):
        return f"sector {sector}: already here"
    for _ in range(3):
        try:
            r = requests.get(f"{TESSCUT}/astrocut", timeout=180,
                             params=dict(ra=RA, dec=DEC, x=13, y=13, units="px", sector=sector))
            r.raise_for_status()
            with zipfile.ZipFile(io.BytesIO(r.content)) as z:
                for n in z.namelist():
                    if n.endswith(".fits") and "/" not in n and ".." not in n:
                        with open(os.path.join(out, n), "wb") as f:
                            f.write(z.read(n))
            return f"sector {sector}: {len(r.content) / 1e6:.1f} MB"
        except Exception as e:
            err = repr(e)[:120]
            time.sleep(5)
    return f"sector {sector}: FAILED {err}"


def gaia():
    out = os.path.join(WORK, "gaia_dr4_epoch_rv.csv")
    if os.path.exists(out):
        return "Gaia velocities: already here"
    err = ""
    for i in range(20):
        try:
            r = requests.get("https://gea.esac.esa.int/data-server/data", timeout=90,
                             params=dict(RETRIEVAL_TYPE="EPOCH_PARAMETERS_RVS_SINGLE", ID=f"Gaia DR4 {GAIA_ID}",
                                         DATA_STRUCTURE="DATAMODEL_STANDARD", FORMAT="csv", RELEASE="Gaia DR4"))
            c = r.content
            if r.ok and c[:2] == b"PK":
                with zipfile.ZipFile(io.BytesIO(c)) as z:
                    c = b"".join(z.read(n) for n in z.namelist() if n.endswith(".csv"))
            if r.ok and c and c[:1] != b"<":
                with open(out, "wb") as f:
                    f.write(c)
                return f"Gaia velocities: {c.count(b'\n')} lines"
            err = str(r.status_code)
        except Exception as e:
            err = repr(e)[:120]
        time.sleep(10)
    return f"Gaia velocities: FAILED {err}"


if __name__ == "__main__":
    with ThreadPoolExecutor(4) as ex:
        jobs = [ex.submit(tess, s) for s in SECTORS] + [ex.submit(gaia)]
        for j in jobs:
            print(j.result(), flush=True)
