"""Visible and infrared brightness of three stars over time, relative to the quiet years before the dust."""
import os

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))


def year(mjd):
    return 2000 + (mjd - 51544.5) / 365.25


for name, start in (("j144352", 58260), ("tyc4479", 57280), ("j135917", 58400)):
    print(name)
    gaia = np.genfromtxt(os.path.join(HERE, name + "_gaia.csv"), delimiter=",", names=True)
    quiet = gaia["mjd"] < start
    base = {b: np.nanmedian(gaia[b + "_flux"][quiet]) for b in ("g", "bp", "rp")}
    late = gaia[gaia["mjd"] > start - 30]
    for night in np.unique(np.round(late["mjd"] / 12)):
        k = np.round(late["mjd"] / 12) == night
        text = " ".join(f"{b.upper()} {100 * (np.median(late[b + '_flux'][k][np.isfinite(late[b + '_flux'][k])]) / base[b] - 1):+.1f}%" for b in base if np.isfinite(late[b + "_flux"][k]).any())
        print(f"  Gaia {year(late['mjd'][k].mean()):.2f}: {text}")
    wise = np.genfromtxt(os.path.join(HERE, name + "_neowise.csv"), delimiter=",", names=True)
    visit = np.round((wise["mjd"] - wise["mjd"][0]) / 182.6)
    for v in np.unique(visit):
        k = visit == v
        print(f"  NEOWISE {year(wise['mjd'][k].mean()):.1f}: W1 {np.nanmedian(wise['w1mpro'][k]):.2f} W2 {np.nanmedian(wise['w2mpro'][k]):.2f} ({k.sum()} exposures)")
