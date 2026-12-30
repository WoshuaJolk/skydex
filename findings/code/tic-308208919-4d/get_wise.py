"""WISE's single exposures (NEOWISE, 3.4 and 4.6 micron, 2013 to 2024) of TIC 308208919 from the public archive at IRSA. Writes wise_exposures.csv. Runs in about 10 seconds.
Kept: exposures with qual_frame and qi_fact above 0, within 2 arcsec of the moving dwarf, magnitude error under 0.2, no artefact flag in that band. Every half-yearly visit is set to its own median, and the two bands of one moment are joined."""
import io, urllib.request, urllib.parse, numpy as np, pandas as pd, astropy.units as u
from astropy.io import ascii; from astropy.time import Time; from astropy.coordinates import SkyCoord, EarthLocation
RA, DEC, PMRA, PMDEC = 7.542088, -34.449942, -105.74, -281.91      # Gaia DR4, epoch 2016.0, mas/yr
q = dict(catalog="neowiser_p1bs_psd", spatial="cone", radius="6", radunits="arcsec", objstr="7.5420 -34.4502", outfmt="1", selcols="ra,dec,mjd,w1mpro,w1sigmpro,w2mpro,w2sigmpro,cc_flags,qual_frame,qi_fact")
d = ascii.read(urllib.request.urlopen("https://irsa.ipac.caltech.edu/cgi-bin/Gator/nph-query?" + urllib.parse.urlencode(q), timeout=100).read().decode(), format="ipac").to_pandas()
yr = 2000 + (d.mjd - 51544.5) / 365.25 - 2016; de = DEC + PMDEC * yr / 3.6e6; ra = RA + PMRA * yr / 3.6e6 / np.cos(np.radians(DEC)); ok = (np.hypot((d.ra - ra) * np.cos(np.radians(DEC)), d.dec - de) * 3600 < 2) & (d.qual_frame > 0) & (d.qi_fact > 0); cc = d.cc_flags.astype(str).str.zfill(4); K = []
for j, b in enumerate(("w1", "w2")):
    k = d[ok & d[b + "mpro"].notna() & (d[b + "sigmpro"] < .2) & (cc.str[j] == "0")]; f = 10**(-.4 * k[b + "mpro"]); v = ((k.mjd - k.mjd.min()) / 40).round(); n = f.groupby(v).transform("size"); f = (f / f.groupby(v).transform("median"))[n >= 5]
    K.append(pd.DataFrame({"mjd": k.mjd[n >= 5].round(6), b + "_flux": f, b + "_error": np.maximum(.921 * k[b + "sigmpro"][n >= 5], 1.4826 * np.median(np.abs(f - f.median())))}))
o = K[0].merge(K[1], on="mjd", how="outer").sort_values("mjd"); a, b = 1 / o.w1_error**2, 1 / o.w2_error**2; a, b = a.fillna(0), b.fillna(0)
o["flux"] = (a * o.w1_flux.fillna(0) + b * o.w2_flux.fillna(0)) / (a + b); o["error"] = (a + b)**-.5
t = Time(o.mjd.values, format="mjd", scale="utc", location=EarthLocation.from_geocentric(0, 0, 0, unit="m")); o.insert(0, "bjd_tdb", (t.tdb + t.light_travel_time(SkyCoord(RA * u.deg, DEC * u.deg), "barycentric")).jd.round(5))
o.drop(columns="mjd").round(4).assign(bjd_tdb=o.bjd_tdb).to_csv("wise_exposures.csv", index=False); print(len(d), "rows,", len(o), "exposures kept; one exposure +-", round(100 * o.error.median(), 1), "%")
