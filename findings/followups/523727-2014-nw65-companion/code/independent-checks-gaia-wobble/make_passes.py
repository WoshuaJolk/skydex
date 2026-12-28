"""Download the Gaia DR4 readings of (523727) 2014 NW65 and average them into one along-scan shift per pass.
Writes passes.csv. Needs: numpy pandas requests."""
import io
import time
from pathlib import Path
import numpy as np
import pandas as pd
import requests

HERE = Path(__file__).resolve().parent
QUERY = "SELECT * FROM gaiadr4.sso_observation WHERE source_id=-4279730026"
TAP = "https://gea.esac.esa.int/tap-server/tap/async"      # queued job: the direct service is often full
job = requests.post(TAP, timeout=60, data=dict(REQUEST="doQuery", LANG="ADQL", FORMAT="csv", PHASE="RUN", QUERY=QUERY)).url
for _ in range(60):
    phase = requests.get(job + "/phase", timeout=60).text.strip()
    if phase in ("COMPLETED", "ERROR", "ABORTED"):
        break
    time.sleep(3)
if phase != "COMPLETED":
    raise SystemExit(f"Gaia archive job ended as {phase}; try again later")
d = pd.read_csv(io.StringIO(requests.get(job + "/results/result", timeout=90).text))
good = d[d.obs_rejected_by_fit.astype(str).str.lower().isin(["false", "0"]) & d.al_orbit_residual.notna()].copy()
pa = np.radians(good.position_angle_scan)
s, c = np.sin(pa), np.cos(pa)


def along_scan(ra_err, dec_err, corr):
    return np.sqrt((s * ra_err) ** 2 + (c * dec_err) ** 2 + 2 * s * c * corr * ra_err * dec_err)


good["e"] = along_scan(good.ra_error_random, good.dec_error_random, good.ra_dec_correlation_random)
good["es"] = along_scan(good.ra_error_systematic, good.dec_error_systematic, good.ra_dec_correlation_systematic)
rows = []
for _, g in good.groupby("transit_id"):
    w = 1 / g.e ** 2
    rows.append(dict(jd_utc=2455197.5 + g.epoch_utc.mean(), ra=g.ra.mean(), dec=g.dec.mean(),
                     scan_pa=g.position_angle_scan.mean(), readings=len(g),
                     shift_mas=(w * g.al_orbit_residual).sum() / w.sum(),
                     err_mas=np.hypot(w.sum() ** -0.5, g.es.median()), g_mag=g.g_mag.median(),
                     gaia_x=g.x_gaia.mean(), gaia_y=g.y_gaia.mean(), gaia_z=g.z_gaia.mean()))
t = pd.DataFrame(rows).sort_values("jd_utc")
t.to_csv(HERE / "passes.csv", index=False)
w = 1 / t.err_mas ** 2
m = (w * t.shift_mas).sum() / w.sum()
print(f"{len(good)} readings, {len(t)} passes, {t.shift_mas.min():.1f} to {t.shift_mas.max():.1f} mas, "
      f"reduced chi-square {(w * (t.shift_mas - m) ** 2).sum() / (len(t) - 1):.2f}")
