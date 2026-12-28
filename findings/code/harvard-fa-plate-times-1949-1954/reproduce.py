"""Recompute the Harvard FA plate times from the recorded ones and test them. Needs only numpy.

Reads fa_exposures.csv and companion_exposures.csv, writes corrections.csv and other_plates.csv.
"""
import csv
import datetime as dt
from collections import Counter
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
LAT, LON = 32.42, -106.5676  # southern New Mexico; LON is the longitude in the recorded times
CLOCK_TO_UT = 7 / 24  # Mountain Standard Time to UT
BLOCKS = {"1949": (10945, 11599), "1950": (11600, 12116), "1954": (13270, 13695)}
PASSED = (12117, 13370)
READ_ON = "2026-12-27"
J2000 = dt.datetime(2000, 1, 1, 12)


def read(name):
    with open(HERE / name, newline="") as f:
        rows = list(csv.DictReader(f))
    when = [dt.datetime.strptime(r["recorded_mid_ut"], "%Y-%m-%dT%H:%M:%S.%f") for r in rows]
    t = np.array([(w - J2000) / dt.timedelta(days=1) for w in when])
    half = np.array([float(r["exptime_min"] or 0) for r in rows]) / 2880
    ra, dec = (np.radians([float(r[k]) for r in rows]) for k in ("ra_deg", "dec_deg"))
    return rows, t, half, ra, dec


def gmst(t):
    return (280.46061837 + 360.98564736629 * t) % 360


def altitude(t, ra, dec):
    h, lat = np.radians(gmst(t) + LON) - ra, np.radians(LAT)
    return np.degrees(np.arcsin(np.clip(np.sin(lat) * np.sin(dec) + np.cos(lat) * np.cos(dec) * np.cos(h), -1, 1)))


def sun(t):
    g = np.radians(357.528 + 0.9856003 * t)
    lam = np.radians(280.46 + 0.9856474 * t + 1.915 * np.sin(g) + 0.02 * np.sin(2 * g))
    eps = np.radians(23.439)
    return np.arctan2(np.cos(eps) * np.sin(lam), np.cos(lam)), np.arcsin(np.sin(eps) * np.sin(lam))


def observable(t, ra, dec):
    return (altitude(t, *sun(t)) < -12) & (altitude(t, ra, dec) > 20)


def correct(t, half, offset=CLOCK_TO_UT):
    # The sidereal reading at the start is taken as a clock time in the same local noon-to-noon day.
    clock = ((gmst(t - half) + LON) % 360) / 360
    noon = np.floor(t + LON / 360) - LON / 360  # t counts days from noon UT
    return noon + ((clock + offset - 0.5 - noon) % 1) + half


def unit(ra, dec):
    return np.c_[np.cos(dec) * np.cos(ra), np.cos(dec) * np.sin(ra), np.sin(dec)]


def nearest(t, ra, dec, comp, comp_unit):
    """Offset in minutes to, and index of, the companion nearest in time within 3 deg and 0.6 d."""
    off, idx = np.full(len(t), np.nan), np.full(len(t), -1)
    for i, (ti, v) in enumerate(zip(t, unit(ra, dec))):
        k = np.flatnonzero(np.abs(comp - ti) < 0.6)
        k = k[comp_unit[k] @ v > np.cos(np.radians(3))]
        if len(k):
            idx[i] = k[np.argmin(np.abs(comp[k] - ti))]
            off[i] = (comp[idx[i]] - ti) * 1440
    return off, idx


def tally(off):
    return f"{int(np.nansum(np.abs(off) < 5))} of {int(np.isfinite(off).sum())}"


def iso(t):
    return (J2000 + dt.timedelta(days=float(t))).strftime("%Y-%m-%dT%H:%M:%S")


def write(name, rows):
    with open(HERE / name, "w", newline="") as f:
        w = csv.DictWriter(f, rows[0], lineterminator="\n")
        w.writeheader()
        w.writerows(rows)


rows, t, half, ra, dec = read("fa_exposures.csv")
comp_rows, comp, _, comp_ra, comp_dec = read("companion_exposures.csv")
comp_unit = unit(comp_ra, comp_dec)
num = np.array([int(r["plate"][2:]) for r in rows])
block = np.select([(num >= a) & (num <= b) for a, b in BLOCKS.values()], list(BLOCKS), "")

start = t - half
sidereal_seconds = ((gmst(start) + LON) * 240) % 60
fingerprint = np.minimum(sidereal_seconds, 60 - sidereal_seconds) < 3.5
ut_minutes = (start * 1440) % 1
whole_ut = np.minimum(ut_minutes, 1 - ut_minutes) < 0.0201  # 1.2 s, with room for rounding

new = correct(t, half)
ok_old, ok_new = observable(t, ra, dec), observable(new, ra, dec)
in_block = (block != "") & ~whole_ut
affected = in_block & ok_new & (fingerprint | ~ok_old)
d_old, _ = nearest(t, ra, dec, comp, comp_unit)
d_new, match = nearest(new, ra, dec, comp, comp_unit)
agrees = np.abs(d_new) < 5
submitted = affected & (fingerprint | agrees)
passed = (num >= PASSED[0]) & (num <= PASSED[1]) & whole_ut & ~fingerprint & ok_old

print("PLATES")
print(f"  consistent with the error {affected.sum()}, submitted {submitted.sum()}, left out {(affected & ~submitted).sum()}")
for b in BLOCKS:
    m = submitted & (block == b)
    print(f"  {b}: submitted {m.sum()} ({rows[np.flatnonzero(m)[0]]['plate']} to {rows[np.flatnonzero(m)[-1]]['plate']}), "
          f"confirmed {(m & agrees).sum()}, provisional {(m & ~agrees).sum()}")
hard = (altitude(t, *sun(t)) > 0) | (altitude(t, ra, dec) < 0)
shift = (new - t) * 24
print(f"  submitted, Sun up or field below the horizon as recorded: {(submitted & hard).sum()}")
print(f"  submitted, not observable as recorded (Sun above -12 or field below 20 deg): {(submitted & ~ok_old).sum()}")
print(f"  submitted, median size of the shift {np.median(np.abs(shift[submitted])):.1f} h, "
      f"range {shift[submitted].min():.1f} to {shift[submitted].max():.1f} h, under 0.5 h: {(np.abs(shift[submitted]) < 0.5).sum()}")

print("FINGERPRINT (start within 3.5 s of a whole sidereal minute; 12% by chance)")
for name, m in [(b, in_block & (block == b)) for b in BLOCKS] + [("fa12117-13290", (num >= 12117) & (num <= 13290))]:
    print(f"  {name}: {fingerprint[m].mean():.0%} of {m.sum()} plates, {(m & ~whole_ut).sum()} of them without a whole-UT-minute start")

print("DARKNESS, all block plates without a whole-UT-minute start: share with Sun below -12 and field above 20 deg")
rng = np.random.default_rng(1)
offsets = np.arange(0, 24, 0.5)
for b in BLOCKS:
    m = in_block & (block == b)
    shuffled = []
    for _ in range(200):
        p = rng.permutation(m.sum())
        shuffled.append(observable(new[m], ra[m][p], dec[m][p]).mean())
    scan = [observable(correct(t[m], half[m], z / 24), ra[m], dec[m]).mean() for z in offsets]
    print(f"  {b}: n={m.sum()} as recorded {ok_old[m].mean():.2f}, corrected {ok_new[m].mean():.2f}, "
          f"corrected with fields shuffled {np.mean(shuffled):.2f} (max {max(shuffled):.2f}); "
          f"clock offsets within 0.02 of the best: {', '.join(f'{z:g}' for z in offsets[np.array(scan) > max(scan) - 0.02])} h")

print("COMPANIONS (KA to KF, field centre within 3 deg) within 5 min, plates consistent with the error")
for b in list(BLOCKS) + ["all"]:
    m = affected & ((block == b) | (b == "all"))
    print(f"  {b}: as recorded {tally(d_old[m])}, corrected {tally(d_new[m])}")
print(f"  submitted plates only: as recorded {tally(d_old[submitted])}, corrected {tally(d_new[submitted])}")
print("  control, corrected times moved by: " + ", ".join(
    f"{h:+g} h {tally(nearest(new[affected] + h / 24, ra[affected], dec[affected], comp, comp_unit)[0])}"
    for h in (-24, -2, -1, -0.5, 0.5, 1, 2, 24)))

print("ORDER: neighbouring submitted plates whose times run backwards")
back = {"as recorded": 0, "corrected": 0}
pairs = 0
for b in BLOCKS:
    m = submitted & (block == b)
    pairs += m.sum() - 1
    back["as recorded"] += (np.diff(t[m]) < 0).sum()
    back["corrected"] += (np.diff(new[m]) < 0).sum()
print(f"  as recorded {back['as recorded']} of {pairs}, corrected {back['corrected']} of {pairs}")

m = (num >= PASSED[0]) & (num <= PASSED[1]) & whole_ut & ~fingerprint
print(f"PASSED: whole-UT-minute starts in fa{PASSED[0]}-{PASSED[1]}: {passed.sum()} of {m.sum()} observable as recorded")

out = []
for i in np.flatnonzero(submitted):
    ev = ["start on a whole sidereal minute"] if fingerprint[i] else []
    ev += [] if ok_old[i] else ["not observable as recorded"]
    ev += [f"{comp_rows[match[i]]['plate']} within 5 min"] if agrees[i] else []
    out.append({
        "archive": "DASCH DR7", "plate_id": rows[i]["plate"], "exposure": rows[i]["exposure"], "block": block[i],
        "recorded_mid_ut": rows[i]["recorded_mid_ut"], "recorded_read_on": READ_ON,
        "corrected_mid_ut": iso(new[i]), "uncertainty_min": 5, "date_uncertainty_days": 1, "shift_h": f"{shift[i]:.3f}",
        "status": "confirmed" if agrees[i] else "provisional", "evidence": "; ".join(ev)})
write("corrections.csv", out)
write("other_plates.csv", [
    {"plate_id": rows[i]["plate"], "exposure": rows[i]["exposure"], "recorded_mid_ut": rows[i]["recorded_mid_ut"],
     "result": "passed" if passed[i] else "left out: not observable as recorded, no other evidence"}
    for i in np.flatnonzero(passed | (affected & ~submitted))])
