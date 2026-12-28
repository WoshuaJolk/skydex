"""Download the public Gaia DR4 spectra: 27 raw visits of B and the mean spectra of eight Sun-like template stars.
One request at a time. Files go to data/ next to this script. Needs requests and pandas."""
import io, os, time, zipfile
import pandas as pd
import requests

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "data")
URL = "https://gea.esac.esa.int/data-server/data"
B = 5321626211032534912


def get(source, kind, folder):
    path = os.path.join(OUT, folder)
    os.makedirs(path, exist_ok=True)
    if os.path.exists(os.path.join(path, f"{source}.done")):
        return
    for attempt in range(4):
        try:
            r = requests.get(URL, timeout=300, params=dict(
                ID=source, RETRIEVAL_TYPE=kind, RELEASE="Gaia DR4", DATA_STRUCTURE="DATAMODEL_STANDARD",
                FORMAT="csv", VALID_DATA="false", USE_ZIP_ALWAYS="true"))
            r.raise_for_status()
            z = zipfile.ZipFile(io.BytesIO(r.content))
            for name in z.namelist():
                with open(os.path.join(path, f"{source}__{os.path.basename(name)}"), "wb") as f:
                    f.write(z.read(name))
            open(os.path.join(path, f"{source}.done"), "w").close()
            print(source, kind, len(z.namelist()), "files", flush=True)
            time.sleep(4)
            return
        except Exception as e:
            print(source, kind, "retry:", type(e).__name__, flush=True)
            time.sleep(10 * (attempt + 1))
    raise SystemExit(f"could not download {kind} for {source}")


if __name__ == "__main__":
    get(B, "EPOCH_SPECTRUM_RVS", "B")
    for s in pd.read_csv(os.path.join(HERE, "templates.csv")).source_id:
        get(int(s), "MEAN_SPECTRUM_RVS", "templates")
