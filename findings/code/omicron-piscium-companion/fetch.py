# Rebuilds the small tables in this folder from public archives: python3 fetch.py (about a minute)
import csv
import subprocess
import urllib.parse
from pathlib import Path

import archive

HERE = Path(__file__).resolve().parent
STAR, COMP = "2572221764290136192", "2572220076368030336"
RA, DEC = 26.348789, 9.158012
COLS = ("source_id,ra,dec,ref_epoch,parallax,parallax_error,pmra,pmra_error,pmdec,pmdec_error,phot_g_mean_mag,"
        "phot_bp_mean_mag,phot_rp_mean_mag,pseudocolour,pseudocolour_error,ruwe,visibility_periods_used,"
        "ipd_frac_multi_peak,unreliable_astrometry,radial_velocity")
Q = {}
Q["gaia_dr4"] = (f"SELECT {COLS} FROM gaiadr4.gaia_source WHERE source_id IN ({STAR},{COMP})")
Q["gaia_dr3"] = (f"SELECT source_id,ra,dec,ref_epoch,parallax,pmra,pmdec,astrometric_params_solved,visibility_periods_used FROM gaiadr3.gaia_source WHERE source_id={COMP}")
Q["hipparcos"] = ("SELECT hip,ra,dec,plx,pm_ra,pm_de,e_pm_ra,e_pm_de FROM public.hipparcos_newreduction WHERE hip=8198")
# every Gaia star within 6 degrees that could have the same distance and roughly the same motion
Q["lookalikes"] = ("SELECT source_id,ra,dec,parallax,parallax_error,pmra,pmdec,phot_g_mean_mag FROM gaiadr4.gaia_source "
     f"WHERE 1=CONTAINS(POINT(ra,dec),CIRCLE({RA},{DEC},6)) AND parallax BETWEEN 9 AND 18 AND parallax_error<1.2 "
     "AND pmra BETWEEN 61 AND 83 AND pmdec BETWEEN 43 AND 65")
archive.many({HERE / k: q for k, q in Q.items()}, 2)

# older surveys, from VizieR (Harvard mirror)
V = "https://vizier.cfa.harvard.edu/viz-bin/asu-tsv"
WANT = [("2MASS", "II/246/out", "RAJ2000,DEJ2000,Date,errMaj,Jmag,e_Jmag,Hmag,e_Hmag,Kmag,e_Kmag,Qflg,Cflg"),
        ("UKIDSS LAS DR9", "II/319/las9", "RAJ2000,DEJ2000,Epoch,Hmag,e_Hmag,Kmag,e_Kmag"),
        ("Pan-STARRS1", "II/349/ps1", "RAJ2000,DEJ2000,Epoch,e_RAJ2000,e_DEJ2000,imag,e_imag,zmag,e_zmag,ymag,e_ymag")]
with open(HERE / "surveys_raw.csv", "w", newline="") as f:
    w = csv.writer(f)
    w.writerow(["survey", "field", "value"])
    for name, src, cols in WANT:
        u = V + "?" + urllib.parse.urlencode({"-source": src, "-c": "26.332900 +9.123730", "-c.rs": "3", "-out": cols})
        t = subprocess.run(["curl", "-s", "-m", "60", u], capture_output=True, text=True).stdout
        rows = [l.split("\t") for l in t.split("\n") if l and l[0] != "#"]
        for k, v in zip(rows[0], rows[3]):
            w.writerow([name, k.strip(), v.strip()])
print("surveys_raw.csv saved")
