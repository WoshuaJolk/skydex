#!/usr/bin/env python3
"""Makes the tables that audit.py reads, from the Gaia archive. Needs numpy, scipy and a network; takes up to an hour.

    python3 fetch_gaia.py OUTPUT_FOLDER

It downloads, for the star itself: raw positions, brightness readings and the low-resolution spectrum; for the stars
already listed in july2014_neighbours.csv: raw positions; for those in bright_spectra.csv: spectra.
The star lists themselves came from the archive queries in QUERIES below.
"""
import base64, csv, math, os, re, struct, sys, time, urllib.parse, urllib.request
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
STAR = 2191868389796910336
DATA = "https://gea.esac.esa.int/data-server/data?ID=Gaia+DR4+{}&RELEASE=Gaia+DR4&RETRIEVAL_TYPE={}&DATA_STRUCTURE=DATAMODEL_GAIA&FORMAT=votable"

# Run on https://gea.esac.esa.int/tap-server/tap/async. CONE is contains(point('ICRS',g.ra,g.dec),circle('ICRS',ra,dec,radius)).
# Parallaxes in the tables are parallax - tentative_parallax_bias (or + 0.04 mas where no bias is given).
COLS = ("g.source_id,g.ra,g.dec,g.parallax,g.parallax_error,g.tentative_parallax_bias,g.ruwe,g.phot_g_mean_mag,g.bp_rp,"
        "a.teff_gspphot,a.azero_gspphot,a.logg_gspphot")
FROM = "from gaiadr4.gaia_source g join gaiadr4.ap_xp a on a.source_id=g.source_id"
QUERIES = {
    # 110 of the stars within 0.35 degrees, nearest first, plus the entry's 20 comparison stars
    "july2014_neighbours": "gaiadr4.gaia_source, 0.35 degrees, G 17.4-18.4, BP-RP 1.4-2.3",
    "faint_stars": f"select {COLS} {FROM} where CONE(1.5 degrees) and g.bp_rp between 1.78 and 1.89 and g.phot_g_mean_mag<18.5"
                   "  -- then G within 0.35 of 17.9082 and ruwe<1.25",
    "dust_stars": f"select {COLS} {FROM} where CONE(0.5 degrees) and g.phot_g_mean_mag<18.3"
                  "  -- then within 12 arcmin, G<17.5, ruwe<1.25, parallax>0",
    "bright stars": f"select {COLS} {FROM} where CONE(1.3 degrees here, 1.1 degrees at six centres 2 degrees away)"
                    " and g.bp_rp between 1.60 and 2.07 and g.phot_g_mean_mag<17.3  -- then ruwe<1.2;"
                    " bright_spectra: G 14.3-16.3, BP-RP 1.70-1.97, a random draw in steps of temperature;"
                    " bright_colours: G 14.6-16.8 and a Pan-STARRS match within 0.5 arcsec",
    "bright_colours": "select ra,dec,g_mean_psf_mag,... from gaiadr2.panstarrs1_original_valid where CONE(0.9 degrees, 1.5 degrees north)"
                      " and i_mean_psf_mag between 13.8 and 17.5 and g_mean_psf_mag-r_mean_psf_mag between 0.98 and 1.28",
}


def votable(raw):
    """Gaia's BINARY2 tables, without astropy."""
    fields = [dict(re.findall(rb'(\w+)="([^"]*)"', m.group(1))) for m in re.finditer(rb"<FIELD ([^>]*)>", raw)]
    data = base64.b64decode(re.search(rb"<STREAM encoding=['\"]base64['\"]>(.*?)</STREAM>", raw, re.S).group(1))
    kind = {b"long": (">i8", 8), b"int": (">i4", 4), b"short": (">i2", 2), b"double": (">f8", 8), b"float": (">f4", 4),
            b"boolean": ("S1", 1), b"unsignedByte": ("u1", 1), b"char": ("S1", 1)}
    p, rows, nm = 0, [], (len(fields) + 7) // 8
    while p < len(data):
        mask = data[p:p + nm]; p += nm; row = {}
        for i, f in enumerate(fields):
            dt, size = kind[f[b"datatype"]]; shape = f.get(b"arraysize", b""); k = 1
            if b"*" in shape:
                k = struct.unpack(">I", data[p:p + 4])[0]; p += 4
            elif shape:
                k = int(shape)
            v = np.frombuffer(data[p:p + k * size], dtype=dt); p += k * size
            if f[b"datatype"] == b"boolean":
                v = np.array([c in (b"T", b"t", b"1") for c in v])
            null = (mask[i // 8] >> (7 - i % 8)) & 1
            row[f[b"name"].decode()] = None if null else (v if shape else v[0])
        rows.append(row)
    return rows


def get(source, product):
    for _ in range(8):
        try:
            return votable(urllib.request.urlopen(DATA.format(source, product), timeout=120).read())
        except Exception as error:  # the archive is often busy
            print(source, product, error, flush=True); time.sleep(5)
    raise SystemExit("archive not reachable")


def passes(rows):
    """Weighted mean of each pass. Group B: passes that Gaia's own solution left out (all of July 2014 here)."""
    out = []
    for r in rows:
        if r["centroid_pos_al"] is None:
            continue
        y, e = np.array(r["centroid_pos_al"], float), np.array(r["centroid_pos_error_al"], float)
        used, group = np.array(r["used_by_agis_al"], bool), "A"
        if not used.any():
            flags = np.array(r["ccd_proc_flags"]); used = flags == 0; used[0] = False; used[1] = flags[1] == 8192; group = "B"
        ok = used & np.isfinite(y) & np.isfinite(e) & (e > 0)
        while ok.any():
            off = np.where(ok, np.abs(y - np.median(y[ok])) / e, 0)
            if off.max() <= 5:
                break
            ok[off.argmax()] = False
        if not ok.any():
            continue
        w = 1 / e[ok] ** 2; mean = (w * y[ok]).sum() / w.sum()
        year = 2010 + (np.array(r["obs_time_tcb"], float)[ok].mean() + float(r["obs_time_bary_corr"] or 0)) / 86400e9 / 365.25
        if group == "B" and year > 2014.7:
            continue
        out.append([int(r["transit_id"]), group, year, mean, w.sum() ** -0.5, np.array(r["scan_pos_angle"], float)[ok].mean(),
                    float(r["parallax_factor_al"]), ((int(r["transit_id"]) >> 15) & 3) + 1, int(ok.sum()), (w * (y[ok] - mean) ** 2).sum(),
                    float(r["g_mag"])])
    return sorted(out, key=lambda q: q[2])


def spectrum(row):
    values, covariance = [], []
    for band in ("bp", "rp"):
        c, e = np.array(row[band + "_coefficients"], float), np.array(row[band + "_coefficient_errors"], float)
        corr = np.eye(len(c)); pairs = [(a, b) for b in range(1, len(c)) for a in range(b)]
        for (a, b), v in zip(pairs, row[band + "_coefficient_correlations"]):
            corr[a, b] = corr[b, a] = v
        values.append(c[:30]); covariance.append((corr * np.outer(e, e))[:30, :30])
    full = np.zeros((60, 60)); full[:30, :30], full[30:, 30:] = covariance
    return np.concatenate(values), full


def main(out):
    os.makedirs(out, exist_ok=True)
    def write(name, head, rows):
        with open(os.path.join(out, name), "w", newline="") as f:
            w = csv.writer(f); w.writerow(head); w.writerows(rows)
    names = [f"bp{i}" for i in range(1, 31)] + [f"rp{i}" for i in range(1, 31)]
    write("gaia_passes.csv", PASS_HEAD, [pass_row(q) for q in passes(get(STAR, "EPOCH_ASTROMETRY"))])
    write("brightness.csv", ["year", "magnitude", "error"], light(get(STAR, "EPOCH_PHOTOMETRY")))
    value, cov = spectrum(get(STAR, "MEAN_SPECTRUM_XP")[0])
    write("star_spectrum.csv", ["coefficient", "value"] + names, [[n, f"{v:.6g}"] + [f"{c:.6g}" for c in row] for n, v, row in zip(names, value, cov)])
    import audit  # the same single-star and scan-angle fits as in the analysis
    rows = [r for r in csv.DictReader(open(os.path.join(HERE, "july2014_neighbours.csv")))]
    write("july2014_neighbours.csv", list(rows[0]), [audit.neighbour_row(int(r["source_id"]), passes(get(int(r["source_id"]), "EPOCH_ASTROMETRY"))) for r in rows])
    rows = [r for r in csv.DictReader(open(os.path.join(HERE, "bright_spectra.csv")))]
    write("bright_spectra.csv", list(rows[0]), [[r["source_id"], r["T"], r["A0"], r["logg"]] + [f"{v:.5g}" for v in spectrum(get(int(r["source_id"]), "MEAN_SPECTRUM_XP")[0])[0]] for r in rows])


PASS_HEAD = ["transit_id", "group", "year", "position_mas", "error_mas", "scan_angle_deg", "parallax_factor", "telescope", "readings", "chi2_within"]


def pass_row(q):
    return [q[0], q[1], f"{q[2]:.6f}", f"{q[3]:.4f}", f"{q[4]:.4f}", f"{q[5]:.4f}", f"{q[6]:.6f}", q[7], q[8], f"{q[9]:.2f}"]


def light(rows):
    good = [r for r in rows if r["g_mag"] is not None and r["g_flux_over_error"] is not None]
    return sorted([[f"{2010 + float(r['g_obs_time']) / 365.25:.6f}", f"{float(r['g_mag']):.5f}", f"{1.0857 / float(r['g_flux_over_error']):.5f}"] for r in good])


if __name__ == "__main__":
    main(sys.argv[1])
