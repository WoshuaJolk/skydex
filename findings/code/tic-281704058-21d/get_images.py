"""Fetches the TESS images around the star from the public archive (TESScut at MAST, no account needed), one file of 15 x 15 pixels per sector, and puts them in a folder.
usage: python3 get_images.py <folder>        (needed for make_light_curve.py and position.py; 5 to 60 MB per sector)"""
import sys, os, io, json, time, zipfile, urllib.request
S = json.load(open("star.json")); out = sys.argv[1]; os.makedirs(out, exist_ok=True)
for s in S["sectors"]:
    name = os.path.join(out, "tic%d_s%04d.fits" % (S["tic"], s))
    if os.path.exists(name): continue
    url = "https://mast.stsci.edu/tesscut/api/v0.1/astrocut?ra=%.6f&dec=%.6f&y=15&x=15&units=px&sector=%d" % (S["ra"], S["dec"], s)
    for k in range(4):
        try:
            z = zipfile.ZipFile(io.BytesIO(urllib.request.urlopen(urllib.request.Request(url, headers={"User-Agent": "python-research"}), timeout=600).read())); f = [n for n in z.namelist() if n.endswith(".fits")]
            if not f: raise RuntimeError("no image: %s" % z.namelist())
            open(name + ".part", "wb").write(z.read(sorted(f)[0])); os.replace(name + ".part", name); print("sector", s, sorted(f), "%.1f MB" % (os.path.getsize(name) / 1e6), flush=True); break
        except Exception as e: print("sector", s, "try", k + 1, repr(e)[:150], flush=True); time.sleep(10 * (k + 1))
