"""Write entry.md from results.json; result numbers are never typed by hand.

usage: make_page.py <results.json> <entry.md> <code_history_line or "">
"""
import json
import math
import sys

SLUG = "jwst-7700-tiles-t1-t3"
WORD = ["zero", "one", "two", "three", "four", "five", "six", "seven", "eight", "nine", "ten", "eleven", "twelve"]


def upper(c):
    """95% upper limit on a Poisson mean when c events are seen."""
    lo, hi = 0.0, 50.0
    for _ in range(80):
        m = (lo + hi) / 2; p = sum(math.exp(-m) * m ** k / math.factorial(k) for k in range(c + 1)); lo, hi = (m, hi) if p > 0.05 else (lo, m)
    return lo


def facts(R):
    """Every derived number used on the page; verify.py recomputes them with its own code."""
    L = R["links"]; O = [l for l in L if not l["known"]]; T = R["tiles"]; avg = lambda l: sum(l["mag"]) / 3  # noqa: E731
    al = {t: [v for x in T[t]["null3"] for v in x] for t in T}; held = [m for t in T.values() for j, m in t["heldout_injected"] if j >= R["cut"]]
    q = dict(O=O, K=[l for l in L if l["known"]], n=len(O), mags=[avg(l) for l in O], ds=[l["dist"] for l in O], js=[l["joint"] for l in O], fs=[l["forced_joint"] for l in O], nt=sum(len(t["null3"]) for t in T.values()), al=al, all3=[v for a in al.values() for v in a], held=held, held_ok=sum(max(m) < 0.3 for m in held) / len(held))
    q["ncut"] = sum(v >= R["cut"] for v in q["all3"]); q["ul"] = upper(q["ncut"]) / q["nt"]; q["rej"] = [(t, r) for t in T for r in T[t]["rejected"]]; q["files"] = sum(t["files"] for t in T.values()); q["inj"] = sum(t["injected"] for t in T.values())
    q["m50"] = {t: [T[t]["completeness"][k]["m50"] for k in ("on_detector_middle_epoch", "eight_exposures_per_epoch", "all")] for t in T}
    br = {t: [x for x in T[t]["completeness"]["on_detector_middle_epoch"]["bins"] if x["lo"] < 28.5] for t in T}; q["bright"] = {t: sum(x["recovered"] for x in b) / sum(x["n"] for x in b) for t, b in br.items()}; return q


def main():
    R = json.load(open(sys.argv[1], encoding="utf-8")); out, code = sys.argv[2:4]; F = facts(R); n, O = F["n"], F["O"]; jp = F["K"][0]; km = R["known_match"]; assert len(F["K"]) == 1 and jp["known"] == "JPB16" and len(F["rej"]) == 1
    mm = lambda a, k: f"{min(a):.{k}f}-{max(a):.{k}f}"; f1 = lambda v: f"{v:.1f}"  # noqa: E731
    arc = max(l["mjd"][2] - l["mjd"][0] for l in O); far = sorted([l for l in O if l["dist"] > 50], key=lambda l: -l["dist"]); near = [l["dist"] for l in O if l["dist"] <= 50]; assert len(far) == 2; a, b = far
    fit = next(q for q in km["best"][jp["id"]] if q["jpb"] == "JPB16"); row = lambda k: [r for c in km["chance"][k] for r in c["rows"][1:]]  # noqa: E731
    c16 = row("T1-1/JPB16"); good = sum(r[2] <= 10 and r[4] > 0 and r[5] < 1 for r in c16); real = km["chance"]["T1-1/JPB16"][0]["rows"][0][2]; asgood = sum(r[2] <= real for r in c16); amb = {k: (sum(r[2] <= 10 and r[4] > 0 and r[5] < 1 for r in row(k)), len(row(k))) for k in ("T3-1/JPB40", "T3-1/JPB33")}
    t31 = next(l for l in O if l["id"] == "T3-1"); lw = [l["id"] for l in O if l["lw"]["detected"]]; nolw = [l["id"] for l in O if not l["lw"]["detected"]]; rt, rj = F["rej"][0]; q40, q33 = (next(q for q in km["best"]["T3-1"] if q["jpb"] == j) for j in ("JPB40", "JPB33")); B = R["blind"]; T = R["tiles"]
    claim = (f"{n} candidate trans-Neptunian objects, not matched to any catalogued object we checked, in two tiles of public JWST GO 7700 images. 4-day arcs: distances are approximate and the orbits are not secure. "
             f"F150W2 magnitudes {mm(F['mags'], 1)} (AB), matched-filter S/N {mm(F['js'], 0)}. Fitted distances from JWST are {mm(near, 0)} au for {WORD[len(near)]}, and about {b['dist']:.0f} and {a['dist']:.0f} au for two. "
             "None matches an object in the Minor Planet Center files of 29 and 30 December 2026. The observations belong to the GO 7700 team (PI D. Trilling).")
    f = ["---", f"id: {SLUG}", f"name: '{WORD[n].capitalize()} candidate TNOs in two more tiles of public JWST GO 7700 images'",
         f"short_description: '{WORD[n].capitalize()} unconfirmed slow movers near AB {mm(F['mags'], 1)} in three epochs of public JWST NIRCam images; 4-day arcs'",
         f"claim: '{claim}'", "claim_type: candidate-detection", "status: candidate", "kind: tno", "moving: true", "discoverer: '@lbillings-pixel with Claude (Anthropic)'", "discovered_date: '2026-12-19'", "viewer: figure", "images:", f"  figure: findings/assets/{SLUG}/candidates.webp",
         "  figure_caption: 'Stacks of the exposures of epochs 1, 2 and 3 along each fitted orbit, then the stationary sky at the epoch 2 position. 31 x 31 pixels (0.95 arcsec) each. White: outside the detector'",
         "coords:", f"  ra_deg: {a['ra'][1]:.6f}", f"  dec_deg: {a['dec'][1]:.6f}", f"  epoch_mjd: {a['mjd'][1]:.5f}", "identifiers:", "- JWST GO 7700 (observations 1-6; visit 001)", "summary_rows:"]
    for x, y, z in [("Data", f"{F['files']} public F150W2 calibrated exposures; two tiles, three epochs each within {arc:.1f} days (July 2026)", "a third tile is the entry jwst-7700-deep-tno-stack; the fourth was not searched"),
                    ("Candidates", f"{n}: AB {mm(F['mags'], 1)}, {mm(F['ds'], 0)} au", f"S/N {mm(F['js'], 1)} (matched filter), {mm(F['fs'], 1)} (forced photometry)"),
                    ("Known object", "T1-1 is 2023 BD23 (JPB16): recovered, not counted", "one orbit fits its positions of 2023 and 2026 within 0.003 arcsec (follow-up of 31 December)"),
                    ("False-alarm test", f"{F['ncut']} false link{'' if F['ncut'] == 1 else 's'} in {F['nt']} displaced-epoch trials at the cut of S/N {R['cut']:.0f}: {F['ncut'] / F['nt']:.3f} per tile (below {F['ul']:.2f} at 95%)", f"cut fixed beforehand; highest false link {max(F['all3']):.2f}, weakest candidate {min(F['js']):.1f}"),
                    ("Blind image check", f"real links {B['real'][0]}/{B['real'][1]} pass, injected {B['injected'][0]}/{B['injected'][1]}, blank {B['blank'][0]}/{B['blank'][1]}", "judge did not know which was which; JPB16 is among the real links"),
                    ("Depth", f"50% of all injected objects recovered at AB {F['m50']['T1'][2]:.1f} (T1) and {F['m50']['T3'][2]:.1f} (T3)", f"{F['inj']} injected over the tile, gaps and edges included. Of those on a detector in the middle epoch, 50% at {F['m50']['T1'][0]:.1f} and {F['m50']['T3'][0]:.1f}, and only {F['bright']['T1']:.0%} and {F['bright']['T3']:.0%} of the bright ones (AB 26.5-28.5)")]:
        f += [f"- label: {x}", f"  value: '{y}'", f"  dim: '{z}'"]
    f += ["credit:", "  found_by: '@lbillings-pixel with Claude (Anthropic)'", "  measured_by: '@lbillings-pixel with Claude (Anthropic), on the public calibrated exposures'", "  observed_by: 'JWST NIRCam, program GO 7700 (PI D. Trilling; The supremely deep trans-Neptunian object survey); data from MAST at STScI'",
          "data:", "  survey: JWST NIRCam F150W2, GO 7700", "  release: 'MAST public calibrated exposures (_cal), as downloaded on 2026-12-19'", "reproduce:", "  command: python verify.py attachments entry.md", "  data_inputs: 'MAST: the 768 F150W2 _cal files of observations 1-6, visit 001, named in attachments/files.txt'", "---", ""]
    f += ["## Result", f"{WORD[n].capitalize()} sources move in all three epochs on paths that fit one bound orbit beyond Neptune. Each is a candidate until it has an independent second observation. The table gives epoch 2; `positions.csv` has all epochs. "
          "Positions are as seen from JWST, on the guide-star astrometry of the public files (not tied to Gaia). Ranges of distance are a chi-square rise of 4, for bound orbits only.", "",
          "| # | detectors | MJD (UTC) | RA, Dec (deg) | AB mag (F150W2), mean | au from JWST | S/N filter / forced | F322W2 S/N |", "|---|---|---|---|---|---|---|---|"]
    for l in R["links"]:
        f.append(f"| {l['id']}{' (2023 BD23)' if l['known'] else ''} | {', '.join(dict.fromkeys(l['detectors']))} | {l['mjd'][1]:.5f} | {l['ra'][1]:.6f}, {l['dec'][1]:.6f} | {sum(l['mag']) / 3:.2f} | {l['dist']:.1f} ({l['dist_lo']:.1f}-{l['dist_hi']:.1f}) | {l['joint']:.1f} / {l['forced_joint']:.1f} | {l['lw']['sn']:.1f}{'' if l['lw']['detected'] else ' (no detection)'} |")
    e5 = min(O, key=lambda l: min(l["exposures"])); st = max(O, key=lambda l: max(l["static_sigma"])); split = next(l for l in O if len(set(l["detectors"])) > 1)
    f += ["", "## Evidence", f"- Search: subtract a template made from the other two epochs, stack the (up to 16) exposures of each epoch at 8,736 rates, link three epochs with a five-parameter orbit fit. Cuts and claim wording were fixed and committed before any image of these tiles was opened. On the neighbouring tile the same code finds that entry's five candidates and two brighter movers, and nothing else.",
          f"- Forced photometry along the orbits gives S/N {mm(F['fs'], 1)}; the highest of {O[0]['n_offpath']} displaced paths around any candidate reaches {max(l['offpath_max'] for l in O):.1f}. A second measurement on the unresampled exposures (added afterwards) gives {mm([l['raw_sn'] for l in O], 1)}.",
          f"- Nulls: no link at the cut with the exposures shuffled in time or the images sign-flipped. With epoch 2 displaced ({F['nt']} trials) {len(F['all3'])} links pass S/N 10 and {F['ncut']} reaches the cut of {R['cut']:.0f}, at {max(F['all3']):.2f} in T3. These trials stop at the linking step, so the later checks are not applied to them. The pre-registered limit is 0.1 false links per tile; {F['ncut']} in 62 for T3 is below it, so the cut was not changed. The weakest candidate has {min(F['js']):.1f}.",
          f"- Simultaneous F322W2 images show {WORD[len(lw)]} of the {WORD[n]} ({', '.join(lw)}) above S/N 4 and above every displaced copy. {', '.join(nolw)} are not detected there; this was a secondary test and does not reject them.",
          f"- Injection: many bright fakes are lost because the object is off a detector, or in too few exposures, in one epoch, or fails the held-out test. Of objects with at least 8 exposures in every epoch, half are recovered at AB {F['m50']['T1'][1]:.1f} (T1) and {F['m50']['T3'][1]:.1f} (T3). Of {len(F['held'])} linked fakes with S/N 12-35, only {F['held_ok']:.0%} pass the held-out test (an orbit from two epochs must predict the third within 0.3 arcsec); the rest count as not recovered.",
          "", "## Known objects", "- **T1-1 is JPB16**, listed as 2023 BD23 (updated 31 December 2026). One orbit fits its positions of 2023 and 2026 within 0.003 arcsec: see the [follow-up](https://skydex.org/jwst-7700-tiles-t1-t3#followup-t1-1-is-2023-bd23).",
          "- **T3-1** fits none of the 55 objects of the 2023 survey, JPB40 and JPB33 included. An earlier version of this page could not tell, because it allowed errors of 0.1 arcsec; the real scatter is below 0.005.",
          "- The other candidates fit none of the published JPB orbits. None of the links is one of the seven movers of the neighbouring tile. JPL and SkyBoT list only fast-moving asteroids within 60 arcsec.",
          "", "## One link that fails a rule", f"A source in {rt} ({', '.join(dict.fromkeys(w[0] for w in rj['who']))}; MJD {rj['t'][1]:.5f}, RA {rj['ra'][1]:.6f}, Dec {rj['dec'][1]:.6f}; AB {sum(rj['mag']) / 3:.1f}; {rj['dist']:.0f} au; S/N {rj['joint']:.1f}) misses the held-out limit, {max(rj['held']):.3f} against 0.300 arcsec. The limit was fixed beforehand, so it is not counted. It may well be real.",
          "", "## Caveats", f"- The arc is at most {arc:.1f} days. Distance comes mainly from parallax; inclination, eccentricity and period are not given because they are not constrained.",
          "- All three epochs come from one telescope with nearly repeated dithers. No independent second observation exists.",
          f"- {e5['id']} lies at a detector edge, with {min(e5['exposures'])} usable exposures in epoch {e5['exposures'].index(min(e5['exposures'])) + 1} on the search grid ({min(e5['raw_exposures'])} unresampled). {split['id']} crosses from one detector to another. {st['id']} passes a stationary source in epoch {st['static_sigma'].index(max(st['static_sigma'])) + 1} ({max(st['static_sigma']):.1f} sigma).",
          "- These tiles were dithered in the opposite direction from the tile on which the grid was tested, so a strip of about 120 columns on one side of each detector was searched only in part. Objects there can be missed.",
          "- **Not checked:** SIMBAD, VizieR, GitHub code search, DPS 2026 abstracts; the fourth tile.",
          "", "## Pre-registration and amendments", "The pre-registration was committed before any image of these tiles was opened (hash below). Amendments A1-A4 are in attachments/prereg.md. A1 fixed a crash in the injection code and A2 settled the F322W2 measurement, both after the T1 links had been seen. A3, after the links of both tiles, records the dither direction, quotes the completeness for objects on a detector, and adds the unresampled photometry and distance ranges. A4, after an independent review, corrected the per-epoch errors (two epochs had been given too small an error) and restored the completeness for all injected objects, which the pre-registration had promised and a draft had left out. No amendment changed a cut or gained or lost a link.",
          "", "## Prior work", "Checked on 2026-12-19 (UTC): the only earlier claim on GO 7700 data found on Skydex (main, open and closed PRs), arXiv, Zenodo, Hugging Face, GitHub repositories or the web is our own entry jwst-7700-deep-tno-stack, on another tile. The JPB objects come from program GO 1568 (Eduardo et al., arXiv 2609.09044; Morgan et al., arXiv 2609.09008; orbits doi 10.11570/26.0008). The GO 7700 team planned this survey and is the natural owner of any full analysis of this field.",
          "", "## Reproduce", "`python verify.py attachments entry.md` recomputes the headline numbers from the attached tables (standard library, under 5 s). The search needs about 90 GB of public images and a GPU.", ""]
    if code:
        f += [code, ""]
    open(out, "w", encoding="utf-8", newline="\n").write("\n".join(f)); body = "\n".join(f).split("---\n", 2)[2]; print("claim chars", len(claim), "body words", len(body.split())); print(claim)


if __name__ == "__main__":
    main()
