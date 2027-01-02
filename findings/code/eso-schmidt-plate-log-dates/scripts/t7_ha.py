"""T7a secondary: hour angle at mid-exposure for plates listed on 31 January against the rest, and darkness"""
from common import *
import datetime as dt
P = plates("ESO100"); g = np.isfinite(P["mjd"]) & np.isfinite(P["ra"]) & (P["method"] == "direct photograph"); d = [dt.date(1858, 11, 17) + dt.timedelta(days=int(np.floor(m + 1e-6))) if np.isfinite(m) else None for m in P["mjd"]]
j = np.array([bool(x and x.month == 1 and x.day == 31) for x in d]); nb = np.array([bool(x and ((x.month == 1 and 24 <= x.day <= 30) or (x.month == 2 and x.day <= 7))) for x in d]); mid = P["mjd"] + P["day"] / 2
ha = (((lst(mid, -70.73) - P["ra"] + 180) % 360) - 180) / 15; o = dict(n31=int((g & j).sum()), ha31=float(np.median(ha[g & j])), ha31_all=[round(float(x), 2) for x in np.sort(ha[g & j])], n_neighbours=int((g & nb).sum()), ha_neighbours=float(np.median(ha[g & nb])), ha_neighbours_10_90=[float(x) for x in np.quantile(ha[g & nb], [.1, .9])], ha_rest=float(np.median(ha[g & ~j])))
from scipy.stats import mannwhitneyu
o["p"] = float(mannwhitneyu(ha[g & j], ha[g & nb]).pvalue); o["p_after_shift"] = float(mannwhitneyu(ha[g & j] - 31 * 3.9426 / 60, ha[g & nb]).pvalue); s = sun_moon(np.where(g, mid + 1, 45000)); alt = altitude(s[0], s[1], np.where(g, mid + 1, 45000), "ESO100"); o["sun_end_31"] = [round(float(x), 1) for x in np.sort(alt[g & j])[::-1][:6]]
save("t7_ha.json", o); print(o)
for i in np.where(g & j)[0][np.argsort(P["n"][g & j])]: print(P["id"][i], d[i], "UT %.2f" % P["hour"][i], "exp %3.0f" % (P["exp"][i] / 60), P["object"][i], "HA %.2f" % ha[i])
