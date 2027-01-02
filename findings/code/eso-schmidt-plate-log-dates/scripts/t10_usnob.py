"""Later: a separate record. Start times of ESO red plates in the USNO-B plate list (GAVO usnob.plates, as read and passed by Wayde Lyle, skydex.org/gavo-usnob-945-misdated-plates). They are rounded to 1e-4 yr, up to 26 min."""
import datetime as dt
from common import *
T = lambda s: dt.datetime.fromisoformat(s[:16]); m = lambda a, b: (a - b).total_seconds() / 60
C = {int(r["plate"]): r for r in csv.DictReader(open(os.path.join(OUT, "eso_schmidt_corrections.csv"), encoding="utf-8")) if r["plate"].isdigit() and r["corrected_start_UT"]}; R = []
for r in read("others/lyle_usnob_eso.csv"):
    n = int(re.sub(r"\D", "", r["plate_id"]))
    if n in C: R.append((n, m(T(r["recorded_ut"]), T(C[n]["corrected_start_UT"])), m(T(r["recorded_ut"]), T(C[n]["recorded_start_UT"]))))
a = np.array([x[1] for x in R]); b = np.array([x[2] for x in R]); o = dict(joined=len(R), within30_of_corrected=int((abs(a) <= 30).sum()), within30_of_listed=int((abs(b) <= 30).sum()), median_min=float(np.median(a)), exceptions=[x for x in R if abs(x[1]) > 30]); print(o); save("t10_usnob.json", o)
