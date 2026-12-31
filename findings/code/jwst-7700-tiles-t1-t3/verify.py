"""Recompute the headline numbers of the entry from the attached tables. Standard library only.

usage: python verify.py <attachments dir> <entry.md>
Every number is checked inside its full sentence. It does not redo the image search.
"""
import csv
import json
import math
import sys


def main():
    d, page = sys.argv[1:3]; R = json.load(open(f"{d}/results.json", encoding="utf-8")); P = list(csv.DictReader(open(f"{d}/positions.csv", encoding="utf-8"))); FL = open(f"{d}/files.txt").read().split(); tx = open(page, encoding="utf-8").read(); _, fm, body = tx.split("---\n", 2); bad = 0

    def check(name, cond, note=""):
        nonlocal bad
        bad += not cond; print("PASS" if cond else "FAIL", name, "" if cond else note[:170])

    def need(name, where, *texts):
        for t in texts:
            check(name, where.count(t) == 1, "| missing: " + t)

    L = R["links"]; C = [l for l in L if l["known"] is None]; J = [l for l in L if l["known"]][0]; T = R["tiles"]; by = {l["id"]: l for l in L}; cut = R["cut"]; W = "zero one two three four five six seven eight nine ten".split(); n = len(C); rng = lambda a, k: f"{min(a):.{k}f}-{max(a):.{k}f}"
    # acceptance rules, applied again to the raw values
    js = {l["id"]: math.sqrt(sum(s * s for s in l["sn"])) for l in L}; mag = {l["id"]: sum(l["mag"]) / 3 for l in L}; cj = [js[l["id"]] for l in C]; cm = [mag[l["id"]] for l in C]; cd = [l["dist"] for l in C]; ff = [l["forced_joint"] for l in C]
    check("joint S/N from the epochs", all(abs(js[l["id"]] - l["joint"]) < 1e-6 for l in L))
    check("every link passes every cut", cut == 12 and all(js[l["id"]] >= 12 and min(l["sn"]) >= 5 and max(l["mag"]) - min(l["mag"]) < 0.75 and l["rms"] < 0.1 and max(l["chi2rate"]) < 11.83 and max(l["held_out"]) < 0.3 and l["forced_joint"] >= 10 and l["forced_joint"] > l["offpath_max"] and l["blind_pass"] for l in L))
    check("numbers of links", all(T[t]["links_at_cut"] == T[t]["passed_checks"] + len(T[t]["rejected"]) and T[t]["passed_checks"] == sum(l["tile"] == t for l in L) for t in T))
    low = tx.lower().replace("unconfirmed", "").replace("discovered_date", ""); check("no stronger label", not any(w in low for w in ("confirmed", "discovery", "discovered", "new object")))
    far = sorted((v for v in cd if v > 50), reverse=True); near = [v for v in cd if v <= 50]; arc = max(l["mjd"][2] - l["mjd"][0] for l in C); top = [l for l in C if l["dist"] == far[0]][0]
    need("claim", fm, f"claim: '{n} candidate trans-Neptunian objects, not matched to any catalogued object we checked, in two tiles of public JWST GO 7700 images. 4-day arcs: distances are approximate and the orbits are not secure. F150W2 magnitudes {rng(cm, 1)} (AB), matched-filter S/N {rng(cj, 0)}. "
         f"Fitted distances from JWST are {rng(near, 0)} au for {W[len(near)]}, and about {far[1]:.0f} and {far[0]:.0f} au for two. None matches an object in the Minor Planet Center files of 29 and 30 December 2026. The observations belong to the GO 7700 team (PI D. Trilling).'\nclaim_type: candidate-detection\nstatus: candidate\n",
         f"name: '{W[n].capitalize()} candidate TNOs in two more tiles of public JWST GO 7700 images'", f"short_description: '{W[n].capitalize()} unconfirmed slow movers near AB {rng(cm, 1)} in three epochs of public JWST NIRCam images; 4-day arcs'",
         f"ra_deg: {top['ra'][1]:.6f}\n  dec_deg: {top['dec'][1]:.6f}\n  epoch_mjd: {top['mjd'][1]:.5f}\n")
    check("two beyond 50 au", len(far) == 2); check("file list", len(FL) == len(set(FL)) == sum(t["files"] for t in T.values()) and all(f.startswith("jw0770000") and f[10:13] == "001" for f in FL))
    need("summary: data", fm, f"value: '{len(FL)} public F150W2 calibrated exposures; two tiles, three epochs each within {arc:.1f} days (July 2026)'\n  dim: 'a third tile is the entry jwst-7700-deep-tno-stack; the fourth was not searched'"); need("data inputs", fm, f"MAST: the {len(FL)} F150W2 _cal files of observations 1-6, visit 001")
    need("summary: candidates", fm, f"value: '{n}: AB {rng(cm, 1)}, {rng(cd, 0)} au'\n  dim: 'S/N {rng(cj, 1)} (matched filter), {rng(ff, 1)} (forced photometry)'")
    tri = [x for t in T.values() for x in t["null3"]]; al = [v for x in tri for v in x]; nc = sum(v >= 12 for v in al); top3 = max(v for x in T["T3"]["null3"] for v in x); pois = lambda m: sum(math.exp(-m) * m ** k / math.factorial(k) for k in range(nc + 1)); ul = next(i / 1e4 for i in range(1, 10 ** 6) if pois(i / 1e4) <= 0.05) / len(tri)
    check("nulls", nc == 1 and top3 == max(al) and all(sum(v >= 12 for x in t["null3"] for v in x) / 62 < 0.1 for t in T.values()) and all(v < 12 for t in T.values() for v in t["null_shuffle"] + t["null_flip"]) and [len(t["null3"]) for t in T.values()] == [62, 62])
    need("summary: false alarms", fm, f"value: '{nc} false link in {len(tri)} displaced-epoch trials at the cut of S/N 12: {nc / len(tri):.3f} per tile (below {ul:.2f} at 95%)'\n  dim: 'cut fixed beforehand; highest false link {max(al):.2f}, weakest candidate {min(cj):.1f}'")
    need("nulls in the body", body, f"no link at the cut with the exposures shuffled in time or the images sign-flipped. With epoch 2 displaced ({len(tri)} trials) {len(al)} links pass S/N 10 and {nc} reaches the cut of 12, at {max(al):.2f} in T3. These trials stop at the linking step, so the later checks are not applied to them. The pre-registered limit is 0.1 false links per tile; {nc} in 62 for T3 is below it, so the cut was not changed. The weakest candidate has {min(cj):.1f}.")
    B = R["blind"]; check("blind verdicts", B["real"][1] == len(L) and B["real"][0] == sum(l["blind_pass"] for l in L)); need("summary: blind check", fm, f"value: 'real links {B['real'][0]}/{B['real'][1]} pass, injected {B['injected'][0]}/{B['injected'][1]}, blank {B['blank'][0]}/{B['blank'][1]}'\n  dim: 'judge did not know which was which; JPB16 is among the real links'")

    def m50(t, k):
        b = T[t]["completeness"][k]["bins"]; f = [x["recovered"] / x["n"] for x in b]
        return [b[i]["lo"] + 0.25 + (f[i] - 0.5) / (f[i] - f[i + 1]) * 0.5 for i in range(len(b) - 1) if f[i] >= 0.5 > f[i + 1]][-1]
    def bright(t):
        b = T[t]["completeness"]["on_detector_middle_epoch"]["bins"][:4]; check(f"bright bins {t}", b[0]["lo"] == 26.5 and b[3]["hi"] == 28.5); return sum(x["recovered"] for x in b) / sum(x["n"] for x in b)
    m, e = "on_detector_middle_epoch", "eight_exposures_per_epoch"
    need("summary: depth", fm, f"value: '50% of all injected objects recovered at AB {m50('T1', 'all'):.1f} (T1) and {m50('T3', 'all'):.1f} (T3)'\n  dim: '{sum(t['injected'] for t in T.values())} injected over the tile, gaps and edges included. Of those on a detector in the middle epoch, 50% at {m50('T1', m):.1f} and {m50('T3', m):.1f}, and only {bright('T1'):.0%} and {bright('T3'):.0%} of the bright ones (AB 26.5-28.5)'")
    h = [x for t in T.values() for s, x in t["heldout_injected"] if 12 <= s < 35]
    need("injection", body, f"half are recovered at AB {m50('T1', e):.1f} (T1) and {m50('T3', e):.1f} (T3). Of {len(h)} linked fakes with S/N 12-35, only {sum(max(x) < 0.3 for x in h) / len(h):.0%} pass the held-out test (an orbit from two epochs must predict the third within 0.3 arcsec); the rest count as not recovered.")
    for l in L:
        need(f"table: {l['id']}", body, f"\n| {l['id']}{' (2023 BD23)' if l['known'] else ''} | {', '.join(dict.fromkeys(l['detectors']))} | {l['mjd'][1]:.5f} | {l['ra'][1]:.6f}, {l['dec'][1]:.6f} | {mag[l['id']]:.2f} | {l['dist']:.1f} ({l['dist_lo']:.1f}-{l['dist_hi']:.1f}) | {js[l['id']]:.1f} / {l['forced_joint']:.1f} | "
             f"{l['lw']['sn']:.1f}{'' if l['lw']['sn'] >= 4 and l['lw']['sn'] > l['lw']['displaced_max'] else ' (no detection)'} |\n")
        q = [r for r in P if r["id"] == l["id"]]; check(f"positions.csv: {l['id']}", len(q) == 3 and all(r["ra_deg"] == f"{l['ra'][k]:.6f}" and r["dec_deg"] == f"{l['dec'][k]:.6f}" and r["mjd_utc"] == f"{l['mjd'][k]:.5f}" and r["ab_mag_f150w2"] == f"{l['mag'][k]:.2f}" for k, r in enumerate(q)))
    need("evidence", body, f"{W[n].capitalize()} sources move in all three epochs on paths that fit one bound orbit beyond Neptune. Each is a candidate until it has an independent second observation.", "Cuts and claim wording were fixed and committed before any image of these tiles was opened. On the neighbouring tile the same code finds that entry's five candidates and two brighter movers, and nothing else.",
         f"Forced photometry along the orbits gives S/N {rng(ff, 1)}; the highest of 400 displaced paths around any candidate reaches {max(l['offpath_max'] for l in C):.1f}. A second measurement on the unresampled exposures (added afterwards) gives {rng([l['raw_sn'] for l in C], 1)}.")
    yes = [l["id"] for l in C if l["lw"]["sn"] >= 4 and l["lw"]["sn"] > l["lw"]["displaced_max"]]; no = [l["id"] for l in C if l["id"] not in yes]
    need("F322W2", body, f"Simultaneous F322W2 images show {W[len(yes)]} of the {W[n]} ({', '.join(yes)}) above S/N 4 and above every displaced copy. {', '.join(no)} are not detected there; this was a secondary test and does not reject them.")
    # known objects: changed on 31 December 2026; the numbers are recomputed by verify.py of the follow-up t1-1-is-2023-bd23
    need("summary: known object", fm, "value: 'T1-1 is 2023 BD23 (JPB16): recovered, not counted'\n  dim: 'one orbit fits its positions of 2023 and 2026 within 0.003 arcsec (follow-up of 31 December)'")
    need("known objects", body, "- **T1-1 is JPB16**, listed as 2023 BD23 (updated 31 December 2026). One orbit fits its positions of 2023 and 2026 within 0.003 arcsec: see the [follow-up](https://skydex.org/jwst-7700-tiles-t1-t3#followup-t1-1-is-2023-bd23).\n- **T3-1** fits none of the 55 objects of the 2023 survey, JPB40 and JPB33 included. An earlier version of this page could not tell, because it allowed errors of 0.1 arcsec; the real scatter is below 0.005.")
    K = R["known_match"]; sh = lambda k: [r for c in K["chance"][k] for r in c["rows"] if r[0] or r[1]]; s40, s33 = sh("T3-1/JPB40"), sh("T3-1/JPB33"); check("scatter of the orbit fits below 0.005 arcsec", max(l["rms"] for l in L) < .005)
    check("no other JPB match", len(s40) == len(s33) and all(min(q["chi2"] / q["dof"] for q in K["best"][l["id"]]) > 3 for l in C if l["id"] != "T3-1"))
    t, r = [(t, r) for t in T for r in T[t]["rejected"]][0]; check("the rejected link fails only the held-out rule", max(r["held"]) >= 0.3 and r["joint"] >= 12 and r["forced_joint"] >= 10 and r["rms"] < 0.1 and max(r["chi2rate"]) < 11.83)
    need("rejected link", body, f"A source in {t} ({', '.join(dict.fromkeys(w[0] for w in r['who']))}; MJD {r['t'][1]:.5f}, RA {r['ra'][1]:.6f}, Dec {r['dec'][1]:.6f}; AB {sum(r['mag']) / 3:.1f}; {r['dist']:.0f} au; S/N {r['joint']:.1f}) misses the held-out limit, {max(r['held']):.3f} against 0.300 arcsec. The limit was fixed beforehand, so it is not counted. It may well be real.")
    w = min(C, key=lambda l: min(l["exposures"])); s = max(C, key=lambda l: max(l["static_sigma"])); x = [l for l in C if len(set(l["detectors"])) > 1]; check("one candidate changes detector", len(x) == 1)
    need("caveats", body, f"The arc is at most {arc:.1f} days. Distance comes mainly from parallax; inclination, eccentricity and period are not given because they are not constrained.", "All three epochs come from one telescope with nearly repeated dithers. No independent second observation exists.",
         f"{w['id']} lies at a detector edge, with {min(w['exposures'])} usable exposures in epoch {w['exposures'].index(min(w['exposures'])) + 1} on the search grid ({min(w['raw_exposures'])} unresampled). {x[0]['id']} crosses from one detector to another. {s['id']} passes a stationary source in epoch {s['static_sigma'].index(max(s['static_sigma'])) + 1} ({max(s['static_sigma']):.1f} sigma).",
         "so a strip of about 120 columns on one side of each detector was searched only in part. Objects there can be missed.", "**Not checked:** SIMBAD, VizieR, GitHub code search, DPS 2026 abstracts; the fourth tile.",
         "corrected the per-epoch errors (two epochs had been given too small an error) and restored the completeness for all injected objects, which the pre-registration had promised and a draft had left out. No amendment changed a cut or gained or lost a link.", "(not tied to Gaia). Ranges of distance are a chi-square rise of 4, for bound orbits only.", "stack the (up to 16) exposures of each epoch at 8,736 rates, link three epochs with a five-parameter orbit fit.", "These tiles were dithered in the opposite direction from the tile on which the grid was tested,", "(Eduardo et al., arXiv 2609.09044; Morgan et al., arXiv 2609.09008; orbits doi 10.11570/26.0008)", "The search needs about 90 GB of public images and a GPU.", "Injection: many bright fakes are lost because the object is off a detector, or in too few exposures, in one epoch, or fails the held-out test. Of objects with at least 8 exposures in every epoch, half", "A1 fixed a crash in the injection code and A2 settled the F322W2 measurement, both after the T1 links had been seen.", "is our own entry jwst-7700-deep-tno-stack, on another tile.", "The GO 7700 team planned this survey and is the natural owner of any full analysis of this field.")
    print("FAILED" if bad else "ALL PASS", bad); sys.exit(1 if bad else 0)


if __name__ == "__main__":
    main()
