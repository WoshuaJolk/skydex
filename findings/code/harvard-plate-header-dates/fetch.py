import pandas as pd, requests, hashlib, time
from pathlib import Path
from astropy.io import fits


def fetch(name, url, sha):
    p = Path(name)
    if not p.exists():
        r = requests.get(url, timeout=180)
        r.raise_for_status()
        p.write_bytes(r.content)
        time.sleep(0.6)
    if hashlib.sha256(p.read_bytes()).hexdigest() != sha:
        print("Product changed, review before using", name)


if __name__ == "__main__":
    for a in pd.read_csv("inputs.csv").itertuples():
        fetch(a.file, a.url, a.sha256)
    for a in pd.read_csv("plates.csv").itertuples():
        name = a.plate + ".fits"
        fetch(
            name, "https://dc.g-vo.org/dasch/q/getprod/qp/fits-16/" + a.plate, a.sha256
        )
        assert pd.Timestamp(fits.getheader(name, 1)["DATE-OBS"]) == pd.Timestamp(
            a.scan_time
        )
