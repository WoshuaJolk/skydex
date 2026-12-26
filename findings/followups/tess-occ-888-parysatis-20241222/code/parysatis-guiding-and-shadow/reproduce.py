"""From a writable scratch folder use python /path/to/reproduce.py --fetch.

Running without --fetch uses previously downloaded raw data in the same folder.
"""
from pathlib import Path
import argparse
import subprocess
import sys

HERE = Path(__file__).resolve().parent


def run(name, *args):
    subprocess.run([sys.executable, str(HERE / name), *args], check=True)


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--fetch", action="store_true")
    p.add_argument("--skip-figure", action="store_true")
    opt = p.parse_args()
    get = ["--fetch"] if opt.fetch else []
    run("photometry.py", *get)
    run("field_check.py", "--folder", "data", "--catalog", str(HERE / "field_tic.csv"))
    if opt.fetch:
        run("geometry_inputs.py")
    run("geometry.py")
    run("kernel_check.py", "--data", "geo_data")
    common = ["--stamp", "data/stamp.fits", "--scene", "scene.npz", "--folder", "data"]
    run("crm.py", *get, *common)
    run("guide.py", *get, *common, "--contacts", "geometry_contacts.npz")
    if not opt.skip_figure:
        run("figure.py")


if __name__ == "__main__":
    main()
