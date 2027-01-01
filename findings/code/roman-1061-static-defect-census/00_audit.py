import os
for v in ("OMP_NUM_THREADS","OPENBLAS_NUM_THREADS","MKL_NUM_THREADS","NUMEXPR_NUM_THREADS"):
    os.environ[v] = "1"
import csv, json, subprocess
import numpy as np

OUT = "work/muse_1061hotpixels"
os.makedirs(OUT, exist_ok=True)
log = []
def say(s):
    print(s, flush=True); log.append(str(s))

def ang_arcsec(ra1, dec1, ra2, dec2):
    dra = (ra1 - ra2) * np.cos(np.radians(0.5 * (dec1 + dec2))) * 3600.0
    ddec = (dec1 - dec2) * 3600.0
    return float(np.hypot(dra, ddec))

rows = list(csv.DictReader(open("data/index/exposures_1061.csv")))
say("exposures_1061.csv rows=%d" % len(rows))
filt_all = {}
for r in rows: filt_all.setdefault(r["filt"], []).append(r)
say("filters in index: " + ", ".join("%s:%d" % (k, len(v)) for k, v in sorted(filt_all.items())))

IMAGING = ["F213", "F062", "F106", "F158", "F146"]
groups = {}
within_shifts = []; between_shifts = []
per_filt = {}
for filt in IMAGING:
    rs = sorted([r for r in rows if r["filt"] == filt], key=lambda r: float(r["mjd_mid"]))
    g = 0; prev = None
    for r in rs:
        if prev is not None:
            sh = ang_arcsec(float(r["target_ra"]), float(r["target_dec"]),
                            float(prev["target_ra"]), float(prev["target_dec"]))
            if sh > 10.0:
                g += 1; between_shifts.append(sh)
            else:
                within_shifts.append(sh)
        groups.setdefault((filt, g), []).append(r); prev = r
    ng = g + 1
    sizes = [len(groups[(filt, i)]) for i in range(ng)]
    exp_t = sorted(set(float(r["exptime"]) for r in rs))
    mjdmin = min(float(r["mjd_mid"]) for r in rs); mjdmax = max(float(r["mjd_mid"]) for r in rs)
    per_filt[filt] = dict(n=len(rs), ngroups=ng, sizes=sizes, exptimes=exp_t, span_d=mjdmax-mjdmin,
                          mjd_min=mjdmin, mjd_max=mjdmax)
    say("%s: n=%d pointings=%d reps=%s exptimes=%s span_d=%.5f mjd=%.5f-%.5f" % (filt, len(rs), ng, sizes, exp_t, mjdmax-mjdmin, mjdmin, mjdmax))

say("within-pointing shifts arcsec: n=%d min=%.3f med=%.3f max=%.3f" % (len(within_shifts), min(within_shifts), float(np.median(within_shifts)), max(within_shifts)))
say("between-pointing shifts arcsec: n=%d min=%.1f med=%.1f max=%.1f" % (len(between_shifts), min(between_shifts), float(np.median(between_shifts)), max(between_shifts)))
say("at nominal 0.11 arcsec/px: within med=%.2f px max=%.2f px; between med=%.0f px min=%.0f px" % (float(np.median(within_shifts))/0.11, max(within_shifts)/0.11, float(np.median(between_shifts))/0.11, min(between_shifts)/0.11))

cent = {}
for (filt, gi), rs in groups.items():
    cent[(filt, gi)] = (float(np.mean([float(r["target_ra"]) for r in rs])),
                        float(np.mean([float(r["target_dec"]) for r in rs])))
cross = {}
for filt in IMAGING:
    if filt == "F158": continue
    offs = []
    for gi in range(per_filt[filt]["ngroups"]):
        ra, dec = cent[(filt, gi)]
        ds = sorted((ang_arcsec(ra, dec, cent[("F158", gj)][0], cent[("F158", gj)][1]), gj) for gj in range(per_filt["F158"]["ngroups"]))
        offs.append([gi, ds[0][1], ds[0][0]])
    cross[filt] = offs
    say("%s group centroids -> nearest F158 group: %s" % (filt, "; ".join("%d->%d:%.2f" % (a,b,c) for a,b,c in offs)))

key_counts = {}
for filt in IMAGING:
    tok = filt.lower()
    pat = "roman/public/1061/L2/.*_%s_cal.asdf" % tok
    n = int(subprocess.check_output(["grep", "-c", pat, "data/index/keys.tsv"]).decode().strip())
    key_counts[filt] = n
    say("keys.tsv cal files 1061 %s: %d (div18=%d)" % (filt, n, n//18))

subset = {}
try:
    import asdf
    f158 = sorted([r for r in rows if r["filt"] == "F158"], key=lambda r: float(r["mjd_mid"]))[:3]
    for r in f158:
        exp = r["exp"]
        for d in (1, 9, 18):
            url = "https://stpubdata.s3.amazonaws.com/roman/public/1061/L2/%s_wfi%02d_f158_wcs.asdf" % (exp, d)
            with asdf.open(url) as af:
                m = af.tree["roman"]["meta"]
                w = af.tree["roman"]["wcs_l2"]
                tra = float(m["pointing"]["target_ra"]); tdec = float(m["pointing"]["target_dec"])
                roll = float(m["wcsinfo"]["roll_ref"])
                try:
                    px, py = w.world_to_pixel_values(tra, tdec)
                    px = float(np.atleast_1d(px)[0]); py = float(np.atleast_1d(py)[0])
                except Exception as e:
                    px = py = float("nan"); say("world_to_pixel failed %s wfi%02d: %s" % (exp, d, e))
            subset["%s_wfi%02d" % (exp, d)] = dict(target_ra=tra, target_dec=tdec, roll_ref=roll, detpix_of_target=[px, py])
            say("WCS %s wfi%02d: target=(%.5f,%.5f) roll_ref=%.4f detpix_of_target=(%.1f,%.1f)" % (exp, d, tra, tdec, roll, px, py))
except Exception as e:
    say("WCS subset FAILED: %s: %s" % (type(e).__name__, e))

cand = {}
for filt in IMAGING:
    lst = [groups[(filt, gi)][0]["exp"] for gi in range(per_filt[filt]["ngroups"])]
    cand[filt] = lst
    say("%s first-exposure-of-pointing list: %s" % (filt, lst))

audit = dict(per_filter=per_filt,
             within_shift_arcsec=dict(n=len(within_shifts), min=min(within_shifts), median=float(np.median(within_shifts)), max=max(within_shifts)),
             between_shift_arcsec=dict(n=len(between_shifts), min=min(between_shifts), median=float(np.median(between_shifts)), max=max(between_shifts)),
             cross_filter=cross, key_counts=key_counts, wcs_subset=subset, first_of_pointing=cand,
             img_span_d=max(per_filt[f]["mjd_max"] for f in IMAGING) - min(per_filt[f]["mjd_min"] for f in IMAGING))
with open(OUT + "/audit.json", "w") as f: json.dump(audit, f, indent=2)
with open(OUT + "/audit.txt", "w") as f: f.write("\n".join(log) + "\n")
say("AUDIT DONE")
