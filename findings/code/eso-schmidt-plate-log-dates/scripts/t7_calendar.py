"""Added later: is 31 January the only calendar date with a shifted hour? Median hour angle of every calendar date, in the log as listed; same for the UK Schmidt."""
from common import *
import datetime as dt, collections
R = {}
for inst in ("ESO100", "SID124"):
    P = plates(inst); g = np.isfinite(P["mjd"]) & np.isfinite(P["ra"]) & (P["method"] == "direct photograph"); mid = P["mjd"] + np.nan_to_num(P["day"]) / 2; ha = (((lst(mid, SITE[inst][0]) - P["ra"] + 180) % 360) - 180) / 15; D = collections.defaultdict(list); Y = collections.defaultdict(list)
    for i in np.where(g)[0]:
        d = dt.date(1858, 11, 17) + dt.timedelta(days=int(np.floor(P["mjd"][i] + 1e-6))); D[d.month, d.day].append(ha[i]); Y[d.year].append(ha[i])
    a = np.array([np.median(v) for v in D.values() if len(v) >= 5]); mad = 1.4826 * np.median(abs(a - np.median(a))); top = sorted(((abs(np.median(v) - np.median(a)) / mad, k, len(v), float(np.median(v))) for k, v in D.items() if len(v) >= 5), reverse=True)[:5]
    R[inst] = dict(dates=len(a), median=float(np.median(a)), scatter=float(mad), top=[dict(date="%02d-%02d" % k, plates=n, median_ha=round(m, 2), sigma=round(float(s), 1)) for s, k, n, m in top], by_year={y: round(float(np.median(v)), 2) for y, v in sorted(Y.items())}, far=int((abs(ha[g]) > 3.5).sum()), n=int(g.sum())); print(inst, R[inst])
save("t7_calendar.json", R)
