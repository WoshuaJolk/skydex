# Takes rest_eye.csv, drops pairs in either double-star catalogue, in any of Gaia DR4's own pair tables, in Kervella et al. 2022
# or in El-Badry et al. 2021; then counts look-alikes nearby to judge chance. Writes vetted.csv.
import glob
import os
import subprocess
import time
from concurrent.futures import ThreadPoolExecutor

import numpy as np
import pandas as pd

import archive

ID = dict(source_id=str, b_source_id=str)
n = pd.read_csv("rest_eye.csv", dtype=ID)
n = n[n.wdss.isna() | (n.wdss == "")]
n = n[~((n.src == "hipparcos") & (n.sep < 1.5) & ((n.g - n.b_phot_g_mean_mag).abs() < 1.5))]   # the star itself, seen by Gaia
n = n[(n.b_parallax / n.b_parallax_error > 8) & (n.b_ruwe.fillna(1) < 2) & (n.dv < 1.2 * n.vesc) & (n.b_ipd_frac_multi_peak.fillna(0) < 10) & (n.au < 30000)]
n = n.drop_duplicates("b_source_id").reset_index(drop=True)
print("pairs in neither double-star catalogue, after quality cuts:", len(n))

# names from the Bright Star Catalogue
L = [l.rstrip("\n").split("\t") for l in open("bsc.tsv") if l.strip() and l[0] != "#"]
b = pd.DataFrame(L[3:], columns=[c.strip() for c in L[0]])
b = b[b.RAJ2000.str.strip() != ""]
h = b.RAJ2000.str.split(expand=True).astype(float)
d = b.DEJ2000.str.replace("[+-]", "", regex=True).str.split(expand=True).astype(float)
bra = 15 * (h[0] + h[1] / 60 + h[2] / 3600)
bde = np.where(b.DEJ2000.str.strip().str.startswith("-"), -1, 1) * (d[0] + d[1] / 60 + d[2] / 3600)
Y = 17.5 / 3.6e6
names = []
for x in n.itertuples():
    c = np.cos(np.radians(x.dec))
    q = np.hypot(((bra - (x.ra - x.pmra * Y / c) + 180) % 360 - 180) * c, bde - (x.dec - x.pmdec * Y)).values * 3600
    i = q.argmin()
    names.append(("HR " + b.HR.values[i].strip() + " " + " ".join(b.Name.values[i].split()), b.Vmag.values[i].strip()) if q[i] < 20 else ("", ""))
n[["name", "V"]] = names

# Gaia's own pair tables, the companion's colour, and what Gaia DR3 knew
I = list(n.b_source_id)
PAIRS = [("gbms_multiples", "source_id1", "source_id2"), ("nss_resolved_pair", "source_id", "source_id_secondary"), ("nss_resolved_pair_supp", "source_id", "source_id_secondary"),
         ("optical_pair", "source_id", "source_id_secondary"), ("resolved_pair_orbit", "source_id", "source_id_secondary")]
Q = {}
for i in range(0, len(I), 250):
    s = ",".join(I[i:i + 250])
    for t, c1, c2 in PAIRS:
        Q[f"raw/own_{t}_{i}"] = f"SELECT {c1} AS a,{c2} AS b FROM gaiadr4.{t} WHERE {c1} IN ({s}) OR {c2} IN ({s})"
    Q[f"raw/col_{i}"] = f"SELECT source_id,pseudocolour FROM gaiadr4.gaia_source WHERE source_id IN ({s})"
    m = n.iloc[i:i + 250]
    ra, de = m.b_ra - 1.5 * m.b_pmra / 3.6e6 / np.cos(np.radians(m.b_dec)), m.b_dec - 1.5 * m.b_pmdec / 3.6e6
    Q[f"raw/dr3_{i}"] = "SELECT source_id,ra,dec,parallax,phot_g_mean_mag FROM gaiadr3.gaia_source WHERE " + " OR ".join(f"1=CONTAINS(POINT(ra,dec),CIRCLE({a:.7f},{e:.7f},0.00025))" for a, e in zip(ra, de))
Q = {k: q for k, q in Q.items() if not os.path.exists(k + ".csv")}
if Q:
    archive.many(Q, 5)
rd = lambda p: pd.concat([pd.read_csv(f, dtype=dict(source_id=str, a=str, b=str)) for f in glob.glob(p)], ignore_index=True)
P = {y for x in rd("raw/own_*").values for y in x}
n["gaia_pair"] = n.b_source_id.isin(P)
n["pseudocolour"] = n.b_source_id.map(rd("raw/col_*").set_index("source_id").pseudocolour)
g = rd("raw/dr3_*")
dist = []
for x in n.itertuples():
    c = np.cos(np.radians(x.b_dec))
    s = np.hypot((g.ra - (x.b_ra - 1.5 * x.b_pmra / 3.6e6 / c)) * c, g.dec - (x.b_dec - 1.5 * x.b_pmdec / 3.6e6)) * 3600
    k = (s + .1 * (g.phot_g_mean_mag.fillna(20) - x.b_phot_g_mean_mag).abs()).values.argmin()
    dist.append(s.values[k] < .8 and pd.notna(g.parallax.values[k]))
n["had_distance_in_dr3"] = dist


def viz(src, out, where):
    """Rows of a VizieR table, as one set of values. Stops the script if the lookup fails, so a failure never counts as 'not listed'."""
    for k in range(5):
        o = subprocess.run(["curl", "-s", "-m", "60", "-G", "https://vizier.cfa.harvard.edu/viz-bin/asu-tsv", "--data-urlencode", "-source=" + src,
                            *where, "-d", f"-out={out}&-out.max=5000"], capture_output=True, text=True).stdout
        if "#Name" in o and "Error=" not in o:
            return {y.strip() for l in o.split("\n") if l and l[0] != "#" for y in l.split("\t")}
        time.sleep(3)
    raise SystemExit("lookup failed " + src)


print("in Gaia's own pair tables:", n.gaia_pair.sum())
n = n[~n.gaia_pair].reset_index(drop=True)
with ThreadPoolExecutor(8) as ex:
    I = list(n.b_source_id)
    K = set().union(*ex.map(lambda i: viz("J/A+A/657/A7/tablea2", "EDR3-Source", ["--data-urlencode", "EDR3-Source=" + ",".join(I[i:i + 40])]), range(0, len(I), 40)))
    print("of the rest, in Kervella 2022:", n.b_source_id.isin(K).sum())
    n = n[~n.b_source_id.isin(K)].reset_index(drop=True)
    # El-Badry 2021, by position: that list files each pair under its brighter star
    cone = lambda p: viz("J/MNRAS/506/2269/catalog", "Source1,Source2", ["--data-urlencode", f"-c={p[0]:.6f} {p[1]:+.6f}", "-d", "-c.rs=12"])
    hit = [i in a for i, a in zip(n.b_source_id, ex.map(cone, zip(n.ra, n.dec)))]
    if "5688439679654664448" not in cone((142.593248, -15.577366)):
        raise SystemExit("a pair known to be in El-Badry 2021 was not found, so the lookup cannot be trusted")
print("of the rest, in El-Badry 2021:", sum(hit))
n = n[~np.array(hit)].reset_index(drop=True)

# how many other stars within 1 degree match as well?
Q, M = {}, {}
for i, r in n.iterrows():
    w, m = 3 * r.b_parallax_error + .05, max(1.2 * np.hypot(r.b_pmra - r.pmra, r.b_pmdec - r.pmdec), .5)
    M[i] = m
    Q[f"raw/look_{i}"] = (f"SELECT source_id,pmra,pmdec FROM gaiadr4.gaia_source WHERE 1=CONTAINS(POINT(ra,dec),CIRCLE({r.ra},{r.dec},1)) AND parallax BETWEEN {r.plx - w} AND {r.plx + w} "
                          f"AND parallax/parallax_error>8 AND pmra BETWEEN {r.pmra - m} AND {r.pmra + m} AND pmdec BETWEEN {r.pmdec - m} AND {r.pmdec + m}")
archive.many(Q, 8)
L = []
for i, r in n.iterrows():
    x = pd.read_csv(f"raw/look_{i}.csv", dtype=dict(source_id=str))
    L.append(int(((np.hypot(x.pmra - r.pmra, x.pmdec - r.pmdec) < M[i]) & ~x.source_id.isin([r.source_id, r.b_source_id])).sum()))
n["lookalikes_1deg"] = L
n["chance_match"] = np.maximum(n.lookalikes_1deg, 1) * (n.sep / 3600) ** 2
n.to_csv("vetted.csv", index=False)
print("in none of the lists:", len(n), " chance below 1 in 1000:", (n.chance_match < 1e-3).sum())
