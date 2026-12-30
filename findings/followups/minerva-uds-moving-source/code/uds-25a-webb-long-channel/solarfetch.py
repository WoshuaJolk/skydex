from pathlib import Path
import requests, concurrent.futures as cf, time


def get(arg):
    fname, url = arg
    try:
        p = Path(fname)
        if p.exists():
            return
        a = requests.get(url, timeout=40)
        a.raise_for_status()
        print(fname, len(a.content), a.content[:25], flush=True)
        if len(a.content) > 3000:
            p.write_bytes(a.content)
    except Exception as e:
        print(str(e)[:180], flush=True)


files = {
    "sun.fits": "https://ssb.stsci.edu/trds/calspec/sun_reference_stis_002.fits",
    "sun2.fits": "https://ssb.stsci.edu/trds/calspec/sun_mod_001.fits",
}
for b in [140, 162, 182, 210, 250, 300, 360, 460]:
    files["F%dM.xml" % b] = (
        "https://svo2.cab.inta-csic.es/theory/fps/fps.php?ID=JWST/NIRCam.F%dM" % b
    )
if __name__ == "__main__":
    with cf.ThreadPoolExecutor(3) as pool:
        list(pool.map(get, files.items()))
