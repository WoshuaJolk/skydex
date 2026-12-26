"""Write the 17 fitted, Gaia-tied positions as ADES PSV (2022), one block per observing team."""
import os
import textwrap
import numpy as np
import pandas as pd
H = os.path.dirname(os.path.abspath(__file__))
A = pd.read_csv(os.path.join(H, "astrometry.csv"))
A = A[A.used == 1]
BLOCKS = [
    ("2015-04-27", "W84", ["DECam observers"], "Archival DECam images, NOIRLab Astro Data Archive. Detections from NSC DR2. The observer names were not available to us."),
    ("2017-04-21", "W84", ["Parker", "Andreu"], "Archival DECam images, NOIRLab prop. 2016B-0279 (PI Finkbeiner, DECaPS). Detections from DECaPS DR1."),
    ("2017-04-2[89]|2017-04-30", "W84", ["E. F. Schlafly", "G. M. Green"], "Archival DECam images, NOIRLab prop. 2016B-0279 (PI Finkbeiner, DECaPS). Detections from DECaPS DR1."),
    ("2018-09-12", "T14", ["CFHT QSO Team"], "Archival CFHT MegaCam images (CADC), run 18BD98 (PI J.-C. Cuillandre). Measured on each exposure."),
]
NOTE = ["Unlisted distant object on a well-measured orbit, in 2:1 resonance with Neptune over 3 million years.",
        "Archival positions from DECam and CFHT, 2015 to 2018. Offered as a single object of scientific interest.",
        "All positions tied to Gaia DR3 field stars. obsTime = mid-exposure UTC."]
L = ["# version=2022"]
n = 0
for pat, code, observers, line in BLOCKS:
    L += ["# observatory", "! mpcCode " + code, "# submitter", "! name P. Friend", "# observers"]
    L += ["! name " + o for o in observers]
    L += ["# measurers", "! name P. Friend", "# telescope", "! design Reflector",
          "! aperture " + ("4.0" if code == "W84" else "3.58"), "! detector CCD", "# comment"]
    L += ["! line " + y for x in [line] + NOTE for y in textwrap.wrap(x, 90)]
    L.append("trkSub|mode|stn|obsTime|ra|dec|rmsRA|rmsDec|astCat|mag|rmsMag|band")
    for r in A[A.utc.str.contains("^(?:" + pat + ")")].itertuples():
        n += 1
        L.append("|".join(["PF26A01", "CCD", code, r.utc, "%.6f" % r.ra_deg, "%+.6f" % r.dec_deg, "%.3f" % r.sigma_arcsec,
                           "%.3f" % r.sigma_arcsec, "Gaia3", "%.1f" % r.mag, "%.1f" % max(.1, 1.09 / r.snr), r.band]))
assert n == len(A) == 17
open(os.path.join(H, "astrometry.psv"), "w").write("\n".join(L) + "\n")
