#!/usr/bin/env python3
"""Offline checks of the lunar pit tables. Requires Python 3.9 or newer."""
import argparse
from collections import Counter, defaultdict
import csv
from decimal import Decimal
from hashlib import sha256
from io import StringIO
import json
import math
from pathlib import Path

HERE = Path(__file__).resolve().parent
PLATES = HERE.parents[1] / "assets" / HERE.name
MANIFEST = "8ed795505402d37b365de2436832214b73de9696cc4e3e29b6a98a7b42997306"


def require(ok, why):
    if not ok:
        raise ValueError(why)


def read_checked(path, digest):
    require(path.is_file() and not path.is_symlink(), f"missing or unsafe file {path.name}")
    data = path.read_bytes()
    require(sha256(data).hexdigest() == digest, f"checksum mismatch for {path.name}")
    return data


def load_inputs(tables_only):
    manifest = read_checked(HERE / "SHA256SUMS.txt", MANIFEST)
    data, plates = {}, set()
    for line in manifest.decode().splitlines():
        digest, name = line.split("  ")
        if name.endswith(".webp"):
            plates.add(name)
            if not tables_only:
                read_checked(PLATES / name, digest)
            continue
        text = read_checked(HERE / name, digest).decode()
        if name.endswith(".json"):
            data[name] = json.loads(text)
        else:
            data[name] = list(csv.DictReader(StringIO(text)))
    return data, plates


def position(field, site, radius):
    # Inverse spherical equirectangular projection, zero-based pixel centers.
    scale = float(field["m_per_px"])
    east = float(field["west_m"]) + (int(site["column"]) + 0.5) * scale
    north = float(field["north_m"]) - (int(site["row"]) + 0.5) * scale
    parallel = math.radians(float(field["standard_parallel_deg"]))
    lon = float(field["central_meridian_deg"]) + math.degrees(east / (radius * math.cos(parallel)))
    return math.degrees(north / radius), lon % 360


def nearest(field, site, atlas, radius):
    lat, lon = position(field, site, radius)
    require(abs(lat - float(site["latitude_deg"])) < 1e-6 and
            abs(lon - float(site["east_deg"])) < 1e-6, "pixel and lunar coordinates disagree")

    def distance(entry):
        a, b = float(entry["latitude_deg"]), float(entry["east_deg"])
        h = (math.sin(math.radians(a - lat) / 2) ** 2 +
             math.cos(math.radians(a)) * math.cos(math.radians(lat)) *
             math.sin(math.radians(b - lon) / 2) ** 2)
        return 2 * radius * math.asin(math.sqrt(min(h, 1)))

    pit = min(atlas, key=distance)
    meters = distance(pit)
    require(pit["id"] == site["atlas_id"] and abs(meters - float(site["distance_m"])) < 0.06,
            f"atlas match differs for {site['site']}")
    return meters


def fractions(hist, scheme):
    good = missing = bad = 0
    for code, n in hist.items():
        k = int(code)
        if scheme == "code_0_15":
            good += n * (k >= 10)
            missing += n * (k == 0)
            bad += n * (k in (2, 3))
        elif scheme == "pct_0_99":
            good += n * (k == 32 or k >= 60)
            missing += n * (k <= 1)
            bad += n * (1 < k < 60 and k != 32)
        else:
            raise ValueError("unknown confidence scheme")
    return tuple(round(n / sum(hist.values()), 4) for n in (good, missing, bad))


def passes(site, ring, scheme, cuts):
    good, missing, bad = fractions(ring["rim"], scheme)
    floor_bad = fractions(ring["floor"], scheme)[2]
    require(round(good * 100, 2) == float(site["rim_good_pct"]) and
            round(floor_bad * 100, 2) == float(site["floor_bad_pct"]), "plot fractions disagree")
    require(float(site["score"]) >= cuts["pit_score_min"] and
            float(site["wall_fraction"]) >= cuts["pit_wall_frac_min"], "score or wall cut failed")
    if site["channel"] == "A":
        require(float(site["drop_ratio"]) >= cuts["pit_dd_ratio_min"] and
                float(site["svf"]) <= cuts["svf_max"] and
                float(site["depth_m"]) >= cuts["pit_depth_min_m"], "resolved-floor cut failed")
    else:
        require(site["channel"] == "B" and float(site["svf"]) <= 0.78 and
                float(site["drop_ratio"]) >= 0.12, "void selection failed")
    return (not ring["edge_clipped"] and good >= cuts["rim_good_frac_min"] and
            missing <= cuts["rim_nodata_frac_max"] and bad <= cuts["rim_bad_frac_max"] and
            (site["channel"] == "B" or floor_bad <= cuts["floor_bad_frac_max"]))


def calibration(rows, cal):
    scores = defaultdict(list)
    for row in rows:
        scores[row["group"]].append(float(row["score"]))
    pits = scores["synth_pit_scores"]
    require(len(pits) == cal["n_synth_steep_pits"], "pit sample size")
    for label, size in [("synth", "n_synth_bowl_craters"), ("real", "n_real_mare_bowls")]:
        neg = scores[label + "_bowl_scores"]
        require(len(neg) == cal[size], "bowl sample size")
        auc = sum((p > b) + 0.5 * (p == b) for p in pits for b in neg) / (len(pits) * len(neg))
        require(auc == cal[f"auroc_pit_score_vs_{label}_bowls"], "AUROC differs")
        print(f"Score AUROC vs {label} bowls ({len(pits)} x {len(neg)}) = {auc:.5f}")
    bins = cal["recall_by_diam"].values()
    hits = sum(round(b["n"] * b["recall"]) for b in bins)
    require(sum(b["n"] for b in bins) == len(pits) and
            hits / len(pits) == cal["synth_pit_recall_at_frozen"], "diameter totals disagree")
    n = cal["n_synth_bowl_craters"]
    false_hits = round(n * cal["synth_bowl_fpr_at_frozen"])
    print(f"Recorded five-cut calibration before confidence filtering: {hits}/{len(pits)} pits,"
          f" {false_hits}/{n} synthetic bowls passed")
    print("Score alone at threshold:", {k: sum(v >= cal["frozen_cuts"]["pit_score_min"]
                                              for v in values) for k, values in scores.items()})


def check_coverage(survey, fields):
    # Nonzero control confidence counts provide a cross-check, not a sensitivity mask.
    histograms = survey["control_conf_histograms"]
    require(set(histograms) == set(survey["control_names"]), "control fields disagree")
    pixels = survey["valid_pixels"]
    scale = {int(f["m_per_px"]) for k, f in fields.items() if k not in histograms}
    require(len(scale) == 1, "mixed scales outside controls")
    control_area = 0
    for key, hist in histograms.items():
        field = fields[key]
        require(sum(hist.values()) == int(field["rows"]) * int(field["columns"]), "grid size")
        n = sum(hist.values()) - hist["0"]
        area = n * int(field["m_per_px"]) ** 2
        require(round(area / 1e6, 2) == float(field["area_km2"]), "control area mismatch")
        control_area += area
        pixels -= n
    rest = pixels * scale.pop() ** 2 / 1e6
    require(round(rest + control_area / 1e6, 2) == survey["area_km2"], "full area mismatch")
    return rest


def check_frames(data, accepted, plates):
    frames = data["frames.csv"]
    profiles = defaultdict(dict)
    for r in data["profiles.csv"]:
        profiles[r["site"]][int(r["offset_m"])] = r
    require(set(profiles) == {f["site"] for f in frames} == set(accepted), "coverage mismatch")
    require(Counter(f["plate"] for f in frames if f["plate"]) == Counter(plates), "plate inventory")
    for site, row in accepted.items():
        p = profiles[site]
        require(len(p) == 161 and p[0]["east_west_conf"] == p[0]["north_south_conf"]
                == row["center_code"], "profile center mismatch")
    for f in frames:
        require(0 < int(f["valid_px"]) <= int(f["width_px"]) * int(f["height_px"]),
                "empty or invalid optical footprint")
    print(f"{len(accepted)} reviewed sites, {len(frames)} usable optical cutouts, {len(plates)} plates")


def main(tables_only=False):
    data, plates = load_inputs(tables_only)
    print("Verified table digests." if tables_only else "Verified table and plate digests.")
    survey = data["survey.json"]
    fields = {r["dtm"]: r for r in data["fields.csv"]}
    require(len(fields) == len(data["fields.csv"]) == survey["dtm_count"], "field count")
    calibration(data["scores.csv"], survey["calibration"])
    atlas, rings = data["atlas.csv"], data["confidence.json"]
    require(len(atlas) == len({p["id"] for p in atlas}) == survey["atlas_size"], "atlas size")
    require(set(rings) == {s["site"] for s in data["sites.csv"]}, "confidence inventory")
    passed, accepted, examples = defaultdict(list), {}, Counter()
    for s in data["sites.csv"]:
        field, name = fields[s["dtm"]], s["site"]
        ok = passes(s, rings[name], field["scheme"], survey["calibration"]["frozen_cuts"])
        require(ok == (s["review"] != "Veto sample"), "unexpected confidence decision")
        if ok:
            passed[s["dtm"]].append(s)
            accepted[name] = s
        else:
            examples[s["dtm"]] += 1
    check_frames(data, accepted, plates)
    controls = survey["control_names"]
    ranks, outcomes, by_channel = {}, Counter(), Counter()
    print("DTM             area km²   raw  veto  pass  unmatched")
    for key, f in fields.items():
        raw, veto, n, unknown = (int(f[k]) for k in ("peaks", "veto", "passed", "unmatched"))
        require(raw == int(f["resolved"]) + int(f["void"]) == veto + n and
                veto >= examples[key] and n == len(passed[key]), f"accounting mismatch for {key}")
        print(f"{key:<14} {f['area_km2']:>9} {raw:5} {veto:5} {n:5} {unknown:10}")
        # Sorting uses only the measured score. Atlas matching comes afterwards.
        ranked = sorted(passed[key], key=lambda r: -float(r["score"]))
        unmatched = 0
        for rank, s in enumerate(ranked, 1):
            distance = nearest(f, s, atlas, survey["moon_radius_m"])
            by_channel[s["channel"]] += 1
            if distance <= survey["atlas_radius_m"]:
                require(s["review"] == "Known pit" and controls.get(key) == s["nearest_atlas"]
                        and key not in ranks, "unexpected control match")
                ranks[key] = (rank, n, distance)
            else:
                unmatched += 1
                require(s["review"] in ("Impact bowl", "Likely stereo spike", "New skylight"),
                        "unclassified site")
                outcomes[s["review"]] += 1
        require(unmatched == unknown, "unmatched count differs")
    require(set(ranks) == set(controls), "missing control")
    for field, (rank, n, d) in ranks.items():
        print(f"{controls[field]}: rank {rank}/{n}, {d:.1f} m from atlas")
    print(f"Top ranks: {sum(r[0] == 1 for r in ranks.values())}/{len(controls)}")
    print("Veto examples checked:", sum(examples.values()), " | Visual judgments:", dict(outcomes))
    rest = check_coverage(survey, fields)
    print(f"Valid DTM pixels: {survey['valid_pixels']:,}")
    for chan, col in [("A", "resolved"), ("B", "void")]:
        print(f"Channel {chan}: {by_channel[chan]}/{sum(int(f[col]) for f in fields.values())} passed")
    for label, subset in [("All", list(fields)), ("Outside controls", [k for k in fields if k not in controls])]:
        area = sum(Decimal(fields[k]["area_km2"]) for k in subset)
        raw, veto = (sum(int(fields[k][col]) for k in subset) for col in ("peaks", "veto"))
        print(f"{label}: {len(subset)} fields, row sum {area} km², veto {veto}/{raw} ({veto/raw:.1%})")
        if label == "All":
            denom = survey["area_km2"]
        else:
            denom = float(area)
            require(round(rest, 2) == denom, "non-control area cross-check failed")
        require(abs(float(area) - denom) <= 0.005 * len(subset), "area rounding mismatch")
        new = sum(r["review"] == "New skylight" and r["dtm"] in subset for r in accepted.values())
        require(new == 0, "zero-event formula does not apply")
        mu = -math.log(0.05)
        print(f"  {new} new. Conditional 95% limit {mu:.9f} / {denom:.2f} = {mu/denom:.9g} per km²")
    print("Bounds assume a homogeneous Poisson process and complete detection in the stated area.")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--tables-only", action="store_true", help="verify a standalone copy without images")
    try:
        main(parser.parse_args().tables_only)
    except (OSError, ValueError, KeyError) as exc:
        raise SystemExit(f"Verification failed: {exc}") from None
