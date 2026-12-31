"""Write entry.md from the result files; no number is typed by hand except fixed inputs of the pre-registration.

usage: make_page.py <dir with the json files> <entry.md> <code_history_line or "">
"""
import json
import math
import sys

SLUG = "jwst-7700-deep-tno-stack"


def fmt(v, n):
    return f"{v:.{n}f}"


def main():
    d, out, code = sys.argv[1:4]; J = lambda f: json.load(open(f"{d}/{f}", encoding="utf-8"))
    R, C, E, D, RM = J("results.json"), J("completeness.json"), J("edge_movers.json"), J("dist_acc.json"), J("raw_movers.json"); TR = J("trail_check.json"); H, EL, AP = J("heldout_inj.json")["summary"], J("edge_loss.json"), J("aperture_corr.json")["summary"]; ap = AP["median"]
    O = R["objects"]; n = len(O); assert n == 5
    mags = [sum(o["mag"]) / 3 for o in O]; ds = [o["dist"] for o in O]; js = [o["filter_joint"] for o in O]; fs = [o["forced_joint"] for o in O]
    nt = len(R["null3"]); n10 = sum(map(len, R["null3"])); top = max(v for t in R["null3"] for v in t); ncut = sum(v >= R["cut"] for t in R["null3"] for v in t)
    ul = 1 - 0.05 ** (1 / nt); rec = [sum(r["rec"][i] for r in RM) for i in (0, 1)]; nres = sum(c["residual"] for r in RM for c in r["real"]); assert sum(not c["residual"] for r in RM for c in r["real"]) == 4; B = R["blind"]; m1, m2 = E
    arc = O[0]["mjd"][2] - O[0]["mjd"][0]; nexp = sum(v["files"] for v in R["per_detector"].values())
    bin_ = {b["lo"]: b["recovered"] / b["n"] for b in C["bins"]}; acc = max(1 - D["p025"], D["p975"] - 1) * 100
    mm = lambda a, k: f"{fmt(min(a), k)}-{fmt(max(a), k)}"
    claim = (f"{n} candidate trans-Neptunian objects, not matched to any catalogued object we checked, in one tile of public JWST GO 7700 images. 4-day arcs: distances are approximate and the orbits are "
             f"not secure. F150W2 magnitudes {mm(mags, 1)} (AB), fitted distances from JWST {mm(ds, 0)} au, matched-filter S/N {mm(js, 0)} over three epochs. None matches an object in the Minor Planet Center files of 29 and 30 December 2026. "
             f"No known object was recovered as a control. The observations belong to the GO 7700 team (PI D. Trilling), whose planned survey this tile is part of.")
    f = []
    f += ["---", f"id: {SLUG}", "name: 'Five candidate faint TNOs in one tile of public JWST GO 7700 images'",
          f"short_description: 'Five unconfirmed slow movers near AB {mm(mags, 1)} in three epochs of public JWST NIRCam images; 4-day arcs'",
          f"claim: '{claim}'", "claim_type: candidate-detection", "status: candidate", "kind: tno", "moving: true", "discoverer: '@lbillings-pixel with Claude (Anthropic)'", "discovered_date: '2026-12-18'",
          "viewer: figure", "images:", f"  figure: findings/assets/{SLUG}/candidates.webp",
          "  figure_caption: 'Each row is one candidate: stacks of the exposures of epochs 1, 2 and 3 along its fitted orbit, then the stationary sky at mid-track. 31 x 31 pixels (0.95 arcsec) each'",
          "coords:", f"  ra_deg: {fmt(O[0]['ra'][1], 6)}", f"  dec_deg: {fmt(O[0]['dec'][1], 6)}", f"  epoch_mjd: {fmt(O[0]['mjd'][1], 5)}", "identifiers:", "- JWST GO 7700 (observations 1, 3, 5; visit 002)", "summary_rows:"]
    rows = [("Data", f"{nexp} public F150W2 calibrated exposures, three epochs over {fmt(arc, 1)} days (July 2026), {fmt(D['area_arcmin2'], 1)} arcmin2 of detector area", "one of four tiles; the other three were not searched"),
            ("Candidates", f"{n}: AB {mm(mags, 1)}, {mm(ds, 0)} au", f"S/N {mm(js, 1)} (matched filter), {mm(fs, 1)} (forced photometry)"),
            ("False-alarm test", f"{ncut} false links in {nt} displaced-epoch trials at the final cut (below {fmt(ul, 2)} per tile at 95%)", f"cut raised from S/N 10 to {fmt(R['cut'], 0)} after the results were seen; at 10 the trials gave {n10}, highest {fmt(top, 1)}"),
            ("Blind image check", f"candidates {B['real'][0]}/{B['real'][1]} pass, injected {B['injected'][0]}/{B['injected'][1]}, blank {B['blank'][0]}/{B['blank'][1]}", "judge did not know which was which"),
            ("Depth", f"50% of injected objects that stay on one detector recovered at AB {fmt(C['m50'], 1)}", f"{len(C['rows'])} injected; about {EL['stay']:.0%} of objects on a detector at mid-time stay on it; includes the final cuts, not the image check"),
            ("Known objects", "No match in JPL or SkyBoT, or to the published JPB orbits", "nor to an object in the Minor Planet Center files of 29 and 30 December 2026; known object JPB16 not recovered on this tile")]
    for a, b, c in rows:
        f += [f"- label: {a}", f"  value: '{b}'", f"  dim: '{c}'"]
    f += ["credit:", "  found_by: '@lbillings-pixel with Claude (Anthropic)'", "  measured_by: '@lbillings-pixel with Claude (Anthropic), on the public calibrated exposures'",
          "  observed_by: 'JWST NIRCam, program GO 7700 (PI D. Trilling; The supremely deep trans-Neptunian object survey); data from MAST at STScI'", "data:", "  survey: JWST NIRCam F150W2, GO 7700", "  release: 'MAST public calibrated exposures (_cal), as listed on 2026-12-18'",
          "reproduce:", "  command: python verify.py attachments entry.md", "  data_inputs: 'MAST: the 384 F150W2 _cal files of observations 1, 3 and 5, visit 002, named in attachments/files.txt'", "---", ""]
    f += ["## Result", f"Five sources move in all three epochs on paths that fit one bound orbit beyond Neptune. Each is a candidate until it has an independent second observation. Positions are as seen from JWST at mid-epoch, on the guide-star astrometry of the public files; they were not tied to Gaia, so their absolute accuracy was not measured. Distances (au) are from JWST.", "",
          "| # | detector | MJD (UTC) | RA, Dec (deg) | AB mag (F150W2) | au | S/N filter / forced | held-out misses (arcsec) |", "|---|---|---|---|---|---|---|---|"]
    for o in O:
        for k in range(3):
            f.append(f"| {o['id'] if k == 0 else ''} | {o['detector'] if k == 0 else ''} | {fmt(o['mjd'][k], 5)} | {fmt(o['ra'][k], 6)}, {fmt(o['dec'][k], 6)} | {fmt(o['mag'][k], 2)} +- {fmt(o['magerr'][k], 2)} | "
                     f"{fmt(o['dist'], 1) if k == 0 else ''} | {fmt(o['filter_joint'], 1) + ' / ' + fmt(o['forced_joint'], 1) if k == 0 else ''} | {', '.join(fmt(h, 3) for h in o['held_out']) if k == 0 else ''} |")
    low = min(O, key=lambda o: min(o["exposures"])); worst = max(O, key=lambda o: max(o["held_out"])); st = max(O, key=lambda o: max(o["static_sigma"])); ke = st["static_sigma"].index(max(st["static_sigma"])) + 1
    f += ["", f"Held-out miss: the orbit from two epochs predicts epoch 1, 2 or 3; the pre-registered limit is 0.3 arcsec. Magnitudes include a measured aperture correction of -{fmt(ap, 2)} (PSF fit to a 1.2 arcsec radius). The PSF is trailed along each object's motion during the 902 s exposures; on {TR['n']} measurements of injected objects the median error is then {fmt(TR['trailed'], 2)} mag ({fmt(TR['stationary'], 2)} without).", "", "## Evidence",
          "- Search: subtract a template made from the other two epochs, stack the (up to 16) exposures of each epoch at 8,736 rates, link three epochs with a five-parameter orbit fit. Cuts and claim wording were fixed before any image was opened; later changes are listed below. The orbit fits use JWST's definitive position from the image headers.",
          f"- Forced photometry on the single exposures, with separate code, gives S/N {mm(fs, 1)}; the highest of {O[0]['n_offpath']} displaced paths around any candidate reaches {fmt(max(o['offpath_max'] for o in O), 1)}.",
          f"- Nulls: no accepted link on any detector with the exposures shuffled in time or the images sign-flipped. With epoch 2 displaced by 5-20 arcsec ({nt} trials over the tile), {n10} links pass S/N 10 (highest {fmt(top, 1)}) and {ncut} pass the final cut of {fmt(R['cut'], 0)}; the weakest candidate has {fmt(min(js), 1)}.",
          f"- Blind image check by a separate reviewer: all {B['real'][1]} candidates, {B['injected'][0]} of {B['injected'][1]} injected look-alikes and {B['blank'][0]} of {B['blank'][1]} blank positions passed.",
          f"- Injection ({len(C['rows'])} moving PSFs in 16 batches, all required to stay on one detector): {bin_[27.0]:.0%} recovered at AB 27.0-27.5, {bin_[28.5]:.0%} at 28.5-29.0, {bin_[29.0]:.0%} at 29.0-29.5, {bin_[29.5]:.0%} at 29.5-30.0, {bin_[30.0]:.0%} at 30.0-30.5. Fitted distances of {D['n']} injected objects with S/N 12-35 scatter by up to {fmt(acc, 1)}% (95%); the injections share the fit's model of the observer, so this tests the fit only.",
          "", "## Two brighter objects, reported separately", "Both cross a detector edge in one epoch, so they fall outside the pre-registered three-epoch rule and are not counted above. Their third epochs were measured afterwards on the unresampled exposures.", "",
          "| object | detector | MJD (UTC) | RA, Dec (deg) | AB mag | S/N (exposures) |", "|---|---|---|---|---|---|"]
    for m in (m1, m2):
        for e in m["epochs"]:
            if e["epoch"] != m["missing_epoch"]:
                f.append(f"| {m['name']} | {m['detector']} | {fmt(e['mjd'], 5)} | {fmt(e['ra'], 6)}, {fmt(e['dec'], 6)} | {fmt(e['mag'] - ap, 2)} | {fmt(e['sn'], 1)} ({e['exposures']}) |")
    f += ["", f"- Mover 1, about {fmt(m1['free']['dist'], 0)} au: found in epoch {m1['missing_epoch']} at S/N {fmt(m1['free']['sn'], 1)} in {m1['free']['exposures']} exposures, with the distance free within 15% (displaced searches reach {fmt(m1['displaced_max'], 1)}). No match to a known object.",
          f"- Mover 2, about {fmt(m2['free']['dist'], 0)} au: epoch {m2['missing_epoch']} is weak evidence (S/N {fmt(m2['free']['sn'], 1)} in {m2['free']['exposures']} exposures, but displaced searches reach {fmt(m2['displaced_max'], 1)}). It was compared with JPB33 and JPB40, each detected in a single 2023 epoch. An earlier version of this page allowed larger position errors and could not exclude them; with errors of 0.010 arcsec neither fits (chi2 109 and 47 for 2 degrees of freedom, [follow-up](https://skydex.org/jwst-7700-tiles-t1-t3#followup-t1-1-is-2023-bd23)). It has only two secure positions, so its errors cannot be checked.",
          "", "## Caveats", f"- The arc is {fmt(arc, 1)} days. Distance comes mainly from parallax; inclination, eccentricity and period are not given because they are not constrained.",
          "- All three epochs come from one telescope, one filter and nearly repeated dithers. No independent second observation exists. The F322W2 images taken at the same time show candidates 1 and 2 but not 3, 4 and 5 ([checked on 31 December 2026](https://skydex.org/jwst-7700-tiles-t1-t3#followup-t1-1-is-2023-bd23)).",
          f"- The S/N cut was raised from 10 to {fmt(R['cut'], 0)} knowing both the null links and the five candidates (amendment A5). None of the five is lost at either cut.",
          f"- The held-out test is weak: of {H['n']} injected objects with S/N 12-35, {H['frac_pass']:.0%} pass it, and with epoch 1 left out 5% miss by more than {fmt(H['p95'][0], 2)} arcsec. Candidate {worst['id']} has the largest miss, {fmt(max(worst['held_out']), 3)} arcsec. Candidate {low['id']} lies near the edge of the dither pattern, with {min(low['exposures'])}-{max(low['exposures'])} usable exposures per epoch (the others have at least {min(min(o['exposures']) for o in O if o is not low)}). Candidate {st['id']} passes a faint stationary source in epoch {ke} ({fmt(max(st['static_sigma']), 1)} sigma).",
          f"- No known object was recovered. JPB16 (AB 27.28) was expected near this tile, but its radial velocity is unmeasured, so its 2026 position can be off by more than a detector width. A search of the unresampled exposures, which recovers {rec[0]} of {rec[1]} fakes of that brightness, finds only the two brighter objects, apart from {nres} residuals on bright stationary sources. Injection is therefore the only recovery test on this tile; JPB16 was found on the [neighbouring one](https://skydex.org/jwst-7700-tiles-t1-t3).",
          "- Completeness is lower near bright movers (a faint track close to a much brighter one is dropped), and objects that cross a detector edge can be missed.",
          "- **Not checked:** SIMBAD, VizieR, GitHub code search, DPS 2026 abstracts; the other three tiles.",
          "", "## Pre-registration and amendments", "Committed before any image was opened. Amendments A1-A8 are in attachments/prereg.md. The text of A1-A4 was written after the first two real links were seen, A5 after all five, A6 after the known-object check, and A7 after an independent review. A1 changed the S/N scale by about 1.2 after a first list of real tracks had been seen. The go/no-go test on the first detector passed narrowly (54% of injected objects recovered; 50% needed). A7 corrected JWST's position (distances fell by about 2%), the magnitude zero point and the completeness, and A8 the trailing of the sources during each exposure, after two further reviews; no candidate was gained or lost.",
          "", "## Prior work", "Checked on 2026-12-18 (UTC): no earlier claim on GO 7700 data found on Skydex (main, open and closed PRs), arXiv, Zenodo, GitHub repositories or the web. The JPB objects come from program GO 1568 (Eduardo et al., arXiv 2609.09044; Morgan et al., arXiv 2609.09008; orbits doi 10.11570/26.0008). Their three-epoch and two-epoch objects do not fit any of the five candidates, nor do its single-epoch detections. The GO 7700 team is the natural owner of any full analysis of this field.",
          "", "## Reproduce", "`python verify.py attachments entry.md` recomputes the headline numbers from the attached tables (standard library, under 5 s). The search needs about 45 GB of public images and a GPU.", ""]
    if code:
        f += [code, ""]
    open(out, "w", encoding="utf-8", newline="\n").write("\n".join(f)); body = "\n".join(f).split("---", 2)[2]
    print("claim chars", len(claim), "body words", len(body.split()), "| 95% upper limit per tile", round(ul, 4), "| acc %", round(acc, 2), "| 5 sigma", math.isfinite(acc))


if __name__ == "__main__":
    main()
