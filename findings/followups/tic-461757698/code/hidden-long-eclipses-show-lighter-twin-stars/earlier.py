"""Run the earlier follow-up's own scripts unchanged, then change one thing at a time.

Needs a SkyDex checkout (its scripts are copied, not edited in place), 4 cores and about 2 minutes."""
import csv, io, os, shutil, subprocess, sys, urllib.parse, zipfile
from fetch import get, GAIA

HERE = os.path.dirname(os.path.abspath(__file__))
OLD = os.path.join(HERE, "..", "one-stretched-orbit-explains-both-eclipses")
ENTRY = os.path.join(HERE, *[".."] * 4, "code", "tic-461757698")
W = os.path.join(HERE, "data", "earlier")
DWARFS = ("https://raw.githubusercontent.com/kcasciotti6338/astr596-project3-kcasciotti/fd022ae7bb4d3b53cbc640c3ec404952850aeb9a/"
          "data/EEM_dwarf_UBVIJHK_colors_Teff.txt")           # mirror of the Pecaut & Mamajek table, version 2022.04.16

os.makedirs(os.path.join(W, "d"), exist_ok=True)
os.makedirs(os.path.join(W, "entry", "461757698"), exist_ok=True)
for f in ("lc.py", "s12.py", "phot.py", "pboot.py", "mass.py", "tess.py"):
    shutil.copy(os.path.join(OLD, f), W)
shutil.copy(os.path.join(ENTRY, "ground.csv"), os.path.join(W, "entry", "461757698"))
for s in (12, 38, 65, 102, 103):
    d = os.path.join(W, "d", f"tc_a_{s}")
    if not os.path.isdir(d):
        zipfile.ZipFile(io.BytesIO(get(f"https://mast.stsci.edu/tesscut/api/v0.1/astrocut?ra=231.794880&dec=-47.588349&y=13&x=13&sector={s}"))).extractall(d)
q = dict(FORMAT="csv", RELEASE="Gaia DR4", DATA_STRUCTURE="DATAMODEL_STANDARD", RETRIEVAL_TYPE="EPOCH_PHOTOMETRY", ID=f"Gaia DR4 {GAIA}")
open(os.path.join(W, "d", f"EPOCH_PHOTOMETRY_{GAIA}.csv"), "wb").write(get("https://gea.esac.esa.int/data-server/data?" + urllib.parse.urlencode(q)))
open(os.path.join(W, "d", "eem.txt"), "wb").write(get(DWARFS))


def run(*a):
    r = subprocess.run([sys.executable, *a], cwd=W, capture_output=True, text=True, env=dict(os.environ, OPENBLAS_NUM_THREADS="1"))
    if r.returncode:
        raise SystemExit(r.stderr[-2000:])
    return r.stdout


run("lc.py", "a"), run("s12.py")
print("== their orbit fit, unchanged\n" + "\n".join(run("phot.py").splitlines()[1:2]))
print("\n".join(l for l in run("pboot.py").splitlines() if l.split()[0] in ("e", "r1+r2", "incl", "surface")))
src = open(os.path.join(W, "mass.py")).read()
open(os.path.join(W, "mass_corrected.py"), "w").write(src.replace(".678", ".7398"))
for name, f in (("published parallax, 0.678 mas", "mass.py"), ("bias-corrected parallax, 0.7398 mas, nothing else changed", "mass_corrected.py")):
    keep = [l for l in run(f).splitlines() if l.startswith(("total mass", "T1", "normal dwarfs", "   M1", "   M2", "   T1", "   T2", "   R1", "   R2", "   K1"))]
    print("== their masses,", name + "\n" + "\n".join(keep))
flux = {}
for r in csv.DictReader(open(os.path.join(HERE, "events.csv"))):
    flux.setdefault(int(r["sector"]), []).append(float(r["star_flux"]) * float(r["aperture_3x3"]))
meas = [sum(flux[s]) / len(flux[s]) for s in (12, 38, 65, 102, 103)]
open(os.path.join(W, "starlight.py"), "w").write(f"""
import numpy as np, phot as F
meas = np.array({meas})
p0 = np.load('d/phot.npy')[0, 1:]
print('== star light their fit needs / star light in the images, sectors 12 38 65 102 103:', np.round(p0[7] * p0[11:] / meas, 2))
old = F.res
F.res = lambda p: np.concatenate([old(p)[:-5], (p[7] * p[11:] / meas - 1) / .03])
c, p = min((F.fit(p0 + np.random.default_rng(s).normal(0, 2 if s else 0, 16) * F.XS) for s in range(10)), key=lambda v: v[0])
print('== same data and code, star light held near the measured value: misfit %.0f, surface brightness ratio in TESS %.2f' % (c, p[8]), F.show(p))
""")
print(run("starlight.py"))
