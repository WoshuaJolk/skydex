"""Check the published D31 measurements and fit summaries with Python 3."""
import csv
import json
from math import hypot, sqrt
from pathlib import Path

HOME = Path(__file__).resolve().parent


def table(name, delim=",", skip=0):
    with (HOME / name).open(encoding="utf8", newline="") as f:
        for _ in range(skip):
            next(f)
        return list(csv.DictReader(f, delimiter=delim))


def rms(pairs):
    return sqrt(sum(float(x)**2 + float(y)**2 for x, y in pairs) / len(pairs))


def main():
    rows = table("arc.csv")
    frames = table("arc_frames.csv")
    psv = table("Find_Orb_input_review_only.psv", "|", 1)
    assert len(rows) == len(psv) == 9
    assert len({a["UTC"][:10] for a in rows}) == 6
    assert len(frames) == len({f["frame"] for f in frames}) == 305
    for r, p in zip(rows, psv):
        assert r["UTC"] == p["obsTime"] and r["station"] == p["stn"]
        assert r["RA_ICRF_deg"] == p["ra"] and r["Dec_ICRF_deg"] == p["dec"]
        group = [f for f in frames if f["stack"] == r["stack"]]
        assert len(group) == int(r["frames"])
        # CF10 is evaluated at a reference time on the fitted track.
        if r["stack"] != "CF10":
            w = [float(f["time_weight"] or 1) for f in group]
            mean = sum(x * float(f["MJD_UTC"]) for x, f in zip(w, group)) / sum(w)
            assert abs(mean - float(r["MJD_UTC"])) * 86400 < 0.001
    for label in ("FO", "uorb"):
        offsets = [(r[label + "_OC_east_arcsec"], r[label + "_OC_north_arcsec"]) for r in rows]
        assert round(rms(offsets), 3) == 0.193
        print(label, "radial RMS (arcsec)", round(rms(offsets), 5))
    runs = table("Find_Orb_runs.csv")
    best = next(r for r in runs if r["tag"] == "packet")
    assert best["used"] == "9" and round(float(best["period"]), 2) == 905.81
    for file, field in (("examples_2008_only.csv", "radial_rms_as"), ("energy_trials.csv", "rms")):
        trials = table(file)
        for r in trials:
            assert abs(rms(json.loads(r["residuals"])) - float(r[field])) < 1e-6
        for bound in (True, False):
            values = [float(r[field]) for r in trials if (float(r["energy"]) < 0) == bound]
            print(file, "bound" if bound else "escape", len(values), "trials, best RMS", round(min(values), 5))
    controls = table("CFHT_controls.csv")
    target = controls[0]
    others = [r for r in controls[1:] if float(r["peak"]) >= float(target["peak"])]
    close = [r for r in others if r["rms"] and float(r["rms"]) <= float(target["rms"])]
    match = [r for r in close if float(r["weak"]) >= float(target["weak"])]
    assert (len(controls)-1, len(others), len(close), len(match)) == (410, 17, 10, 1)
    print("Matching comparison:", match[0]["index"])
    for r in table("omitted_observations.csv"):
        print("Omitted", r["omitted"], r["stack"], r["Find_Orb_miss_arcsec"], "arcsec")
    assert len(table("other_nights.csv")) == 41


if __name__ == "__main__":
    main()
