#!/usr/bin/env python3
"""Reproduce the 2026-12-15 Roman program 1091 third-epoch measurements of candidate CT1.

Default (offline): recompute every derived number quoted in the follow-up from the
bundled table ct1_p1091_l4_24.csv (24 level-4 catalog positions) and ct1_blank_checks.csv.

Optional --fetch: re-download the 24 public level-4 source catalogs (*_cat.parquet)
from MAST and rebuild the 24-position table from scratch, then run the same fits.
Only catalog files are fetched (a few MB each); no login is needed.

    python3 reproduce.py
    python3 reproduce.py --fetch            # needs numpy and pyarrow

Times in the bundled table are exposure START times (UTC, and ET = UTC-5).
"""
import csv
import math
import os
import sys
import tempfile
import urllib.parse
import urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
TABLE = os.path.join(HERE, "ct1_p1091_l4_24.csv")
BLANKS = os.path.join(HERE, "ct1_blank_checks.csv")
MAST_DL = "https://mast.stsci.edu/api/v0.1/Download/file?uri=mast:Roman/product/"

# Straight-line prediction used to look for the source: the two-epoch ("baseline")
# orbit forecast of Wentao Li, december.csv in the roman-cosmos-turning-track follow-up,
# interpolated linearly between 06:00 and 11:30 UTC on 2026-12-15.
PRED_T0, PRED_T1 = 6.0, 11.5
PRED_RA = (150.175791736, 150.173958716)
PRED_DEC = (2.34350258794, 2.3427200242)
PRED_MEDIAN_RADIUS = 6.836  # arcsec, december.csv, baseline model, 06:00 UTC

# Epoch quoted for the fitted position: mean time of the 15-detection tracklet that
# seeded the search (08:34:48 UTC = 03:34:48 ET).
EPOCH_HR = 8.580103851851852
COSD = math.cos(math.radians(2.343))


def predict(t_hr):
    f = (t_hr - PRED_T0) / (PRED_T1 - PRED_T0)
    return PRED_RA[0] + f * (PRED_RA[1] - PRED_RA[0]), PRED_DEC[0] + f * (PRED_DEC[1] - PRED_DEC[0])


def start_hour(iso):
    hms = iso.split("T")[1].split(":")
    return int(hms[0]) + int(hms[1]) / 60.0 + float(hms[2]) / 3600.0


def linfit(t, y):
    n = len(t)
    tm = sum(t) / n
    ym = sum(y) / n
    sxx = sum((a - tm) ** 2 for a in t)
    sxy = sum((a - tm) * (b - ym) for a, b in zip(t, y))
    slope = sxy / sxx
    return slope, ym  # value at t = tm is the mean


def fit_track(rows, label):
    t = [start_hour(r["exposure_start_utc"]) for r in rows]
    ra = [float(r["ra_deg"]) for r in rows]
    dec = [float(r["dec_deg"]) for r in rows]
    tm = sum(t) / len(t)
    sra, ram = linfit(t, ra)
    sdec, decm = linfit(t, dec)
    vra = sra * COSD * 3600.0
    vdec = sdec * 3600.0
    rms_ra = math.sqrt(sum(((a - (ram + sra * (x - tm))) * COSD * 3600.0) ** 2 for a, x in zip(ra, t)) / len(t)) * 1000
    rms_dec = math.sqrt(sum(((b - (decm + sdec * (x - tm))) * 3600.0) ** 2 for b, x in zip(dec, t)) / len(t)) * 1000
    ra_ep = ram + sra * (EPOCH_HR - tm)
    dec_ep = decm + sdec * (EPOCH_HR - tm)
    pra, pdec = predict(EPOCH_HR)
    off = math.hypot((ra_ep - pra) * COSD, dec_ep - pdec) * 3600.0
    span = max(t) - min(t)
    print(f"[{label}] n = {len(rows)}, span = {span:.2f} h "
          f"({rows[0]['exposure_start_utc'][11:19]} to {rows[-1]['exposure_start_utc'][11:19]} UTC start)")
    print(f"  fit at 08:34:48 UTC (03:34:48 ET): RA {ra_ep:.6f}, Dec {dec_ep:+.6f}")
    print(f"  velocity (east, north) = ({vra:+.4f}, {vdec:+.4f}) arcsec/h, rate {math.hypot(vra, vdec):.4f} arcsec/h")
    print(f"  RMS about the line = ({rms_ra:.1f}, {rms_dec:.1f}) mas (RA*cos Dec, Dec)")
    print(f"  offset from two-epoch orbit prediction at that epoch = {off:.2f} arcsec "
          f"(prediction median radius {PRED_MEDIAN_RADIUS:.1f} arcsec)")
    return vra, vdec


def detector_shifts(rows):
    for det in sorted({r["detector"] for r in rows}):
        sub = [r for r in rows if r["detector"] == det]
        dx = float(sub[-1]["x_px"]) - float(sub[0]["x_px"])
        dy = float(sub[-1]["y_px"]) - float(sub[0]["y_px"])
        xs = [float(r["x_px"]) for r in sub]
        print(f"  {det}: {len(sub)} detections, detector shift {math.hypot(dx, dy):.1f} px, x range {min(xs):.1f}-{max(xs):.1f}")


def photometry(rows):
    print("[photometry] median level-4 PSF-fit AB per filter (3 detectors each)")
    med = {}
    for f in ["F062", "F087", "F106", "F129", "F146", "F158", "F184", "F213"]:
        v = sorted(float(r["catalog_psf_ab"]) for r in rows if r["filter"] == f)
        med[f] = v[len(v) // 2]
        print(f"  {f}: {', '.join(f'{x:.2f}' for x in v)}  median {med[f]:.2f}")
    print(f"  F062 - F158 (medians) = {med['F062'] - med['F158']:.2f} mag")
    print("[level-2 cutouts] one exposure per filter")
    for r in rows:
        if r["l2_checked"] == "yes":
            print(f"  {r['fileset']}: SNR {float(r['l2_snr_2p5px']):.1f}, FWHM {float(r['l2_fwhm_px']):.2f} px "
                  f"(stars {float(r['l2_star_fwhm_px']):.2f}), AB {float(r['l2_ab_local_zp']):.2f}, DQ {r['l2_dq_core']}")


def blanks():
    print("[blank checks] level-2 cutouts at positions where CT1 is not expected on 2026-12-15")
    with open(BLANKS, newline="") as fh:
        for b in csv.DictReader(fh):
            print(f"  {b['label']} {b['fileset']}: RA {b['ra_deg']}, Dec {b['dec_deg']}, "
                  f"SNR {float(b['snr_2p5px']):+.2f}, 5-sigma limit AB {float(b['5sig_limit_ab']):.2f}, DQ {b['dq_core']}")


def fetch_catalog(fileset, cache):
    os.makedirs(cache, exist_ok=True)
    dest = os.path.join(cache, f"{fileset}_cat.parquet")
    if os.path.exists(dest) and os.path.getsize(dest) > 0:
        return dest
    url = MAST_DL + urllib.parse.quote(f"{fileset}_cat.parquet")

    class NoRedirect(urllib.request.HTTPRedirectHandler):
        def redirect_request(self, *a, **k):
            return None

    opener = urllib.request.build_opener(NoRedirect)
    try:
        resp = opener.open(urllib.request.Request(url), timeout=120)
        data = resp.read()
        resp.close()
        with open(dest, "wb") as fh:
            fh.write(data)
    except urllib.error.HTTPError as e:
        if e.code not in (301, 302, 303, 307, 308):
            raise
        loc = urllib.parse.urljoin(url, e.headers["Location"]).replace(".amazonaws.com:443/", ".amazonaws.com/", 1)
        urllib.request.urlretrieve(loc, dest)
    return dest


def rebuild_from_mast(rows):
    import numpy as np
    import pyarrow.parquet as pq

    cache = os.path.join(tempfile.gettempdir(), "ct1_p1091_catalogs")
    out = []
    for r in rows:
        fs = r["fileset"]
        t = pq.read_table(fetch_catalog(fs, cache))
        ra = t["ra_psf"].to_numpy(zero_copy_only=False).astype(float)
        dec = t["dec_psf"].to_numpy(zero_copy_only=False).astype(float)
        bad = ~np.isfinite(ra)
        if bad.any():
            ra = np.where(bad, t["ra_centroid"].to_numpy(zero_copy_only=False).astype(float), ra)
            dec = np.where(bad, t["dec_centroid"].to_numpy(zero_copy_only=False).astype(float), dec)
        # Match against the tabulated Dec 15 position of this exposure, which lies on the
        # fitted Dec 15 track (within 0.042 arcsec). The two-epoch orbit forecast predict(t)
        # is about 3.26 arcsec away, so it is only used to report that offset.
        tra, tdec = float(r["ra_deg"]), float(r["dec_deg"])
        dist = np.hypot((ra - tra) * COSD, dec - tdec) * 3600.0
        i = int(np.nanargmin(dist))
        pra, pdec = predict(start_hour(r["exposure_start_utc"]))
        off_pred = np.hypot((ra[i] - pra) * COSD, dec[i] - pdec) * 3600.0
        new = dict(r)
        new["ra_deg"] = f"{ra[i]:.7f}"
        new["dec_deg"] = f"{dec[i]:.7f}"
        flag = "HIT" if dist[i] <= 0.4 else "MISS"
        print(f"  {fs}: {flag}, nearest catalog source {dist[i]:.3f} arcsec from the fitted Dec 15 track position "
              f"(table RA {tra:.7f} Dec {tdec:+.7f}); RA {ra[i]:.7f} Dec {dec[i]:+.7f}; "
              f"{off_pred:.2f} arcsec from the two-epoch orbit prediction")
        out.append(new)
    print(f"catalogs cached in {cache} (delete when done)")
    return out


def main():
    with open(TABLE, newline="") as fh:
        rows = list(csv.DictReader(fh))
    rows.sort(key=lambda r: r["exposure_start_utc"])
    if "--fetch" in sys.argv:
        print("[fetch] rebuilding the 24 positions from public MAST level-4 catalogs")
        rows = rebuild_from_mast(rows)
    print(f"detections: {len(rows)}; filters: {', '.join(sorted({r['filter'] for r in rows}))}; "
          f"detectors: {', '.join(sorted({r['detector'] for r in rows}))}")
    fit_track(rows, "all 24")
    inner = [r for r in rows if r["detector"] != "WFI13"]
    fit_track(inner, "excluding WFI13 edge positions")
    print("[detector motion]")
    detector_shifts(rows)
    photometry(rows)
    blanks()


if __name__ == "__main__":
    main()
