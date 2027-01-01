"""07_bundle.py — concatenate the small result tables into one staged tables.txt
(with a '### <original name>' header line before each), per the staging guidance.
The row-level measurements.csv is deliberately NOT bundled (scripts rebuild it).
"""
import os
for v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS", "NUMEXPR_NUM_THREADS"):
    os.environ[v] = "1"
ROOT = os.environ.get("SKY_ROOT", "."); W = ROOT + "/work/muse_edfpersistence/"
FILES = ["pairs.csv", "summary.txt", "gates.txt", "summary_extra.txt", "fit_bins.csv",
         "controls_measured.csv", "planted_proof.csv"]
out = []
for f in FILES:
    p = W + f
    if not os.path.exists(p):
        out.append("### %s\n(MISSING — run the pipeline)\n" % f)
        continue
    out.append("### %s\n%s\n" % (f, open(p).read().rstrip()))
txt = "\n".join(out)
open(W + "tables.txt", "w").write(txt)
print("tables.txt written: %d bytes from %d files" % (len(txt), len(FILES)))
