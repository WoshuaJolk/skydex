"""Write the page and its details file from results/. usage: make_page.py <results_dir> <history_url_or_-> <prereg_hash> <simbad: read|unread> <entry.md> <details.md>"""
import csv, json, re, sys
from pathlib import Path
R = Path(sys.argv[1]); J = lambda n: json.load(open(R / n, encoding="utf8")); rd = lambda n: list(csv.DictReader(open(R / n, encoding="utf8"))); e = lambda v: "0" if v == 0 else "%.0e" % v
C = [c for c in J("classes.json") if c["cls"] == "A"]; RU, F, NB, PX, PT = J("rules.json"), J("followup.json"), J("neighbours.json"), J("pixels.json"), J("prediction_test.json"); S = {int(s["tic"]): s for s in rd("stars.csv")}; NS = rd("nss.csv")
AL, P2, RC, VX, RS = J("alias2.json"), J("pos2.json"), J("recall.json"), J("vsx.json"), J("rolo_search.json"); p2 = lambda t, f, k="fit": next(r for r in P2["stars"] if r["tic"] == t and abs(r["f"] - f) < .005)["floors"][k]
LEAD = 82682307; ru = lambda t, f: next(r for r in RU if r["tic"] == t and abs(r["f"] - f) < .005); pt = lambda t: PT[str(t)]["combined"][0]["p"]; nm = lambda t: S[t]["name"]
OKS = sorted({r["tic"] for r in RU if r["passes"]}, key=lambda t: (t != LEAD, min(c["p"] for c in C if c["tic"] == t), t)); OUT = sorted({c["tic"] for c in C} - set(OKS)); SIX = OKS[1:]
used = [s for s in S.values() if int(s["sectors_used"])]; N = len(used); I = lambda k, T=used: sum(int(s[k]) for s in T); pc = [round(100 * I(k) / N) for k in ("found40", "found80", "found160")]
g1 = re.search(r"with data (\d+), testable (\d+), recovered (\d+)", (R / "gate1.txt").read_text()).groups(); ps = lambda p: "below 1e-300" if p == 0 else e(p)
good = {t: sorted(c["f"] for c in C if c["tic"] == t and ru(t, c["f"])["passes"]) for t in OKS}; L = good[LEAD]; six = [f for t in SIX for f in good[t]]; sb = next(n for n in NS if n["tic"] == str(LEAD) and n["solution_type"] == "SB1")
lad = sorted(next(p["f"] for p in F[str(LEAD)]["peaks"] if abs(p["f"] - c["f"]) < .02) for c in C if c["tic"] == LEAD); gaps = [b - a for a, b in zip(lad, lad[1:])]; small, big = [g for i, g in enumerate(gaps) if i % 2 == 0], [g for i, g in enumerate(gaps) if i % 2]
idx = [float(S[t]["index_5200_mmag"]) for t in SIX]; typed = [f"{nm(t)} {S[t]['published_type']}" for t in SIX if S[t]["published_type"]]; und = [t for t in OKS if AL[str(t)]["verdict"] != "f"]; clear = [t for t in OKS if AL[str(t)]["verdict"] == "f"]
weak = [t for t in clear if min(AL[str(t)]["planted_f"]) <= max(AL[str(t)]["planted_alias"])]
ALS = ("for all seven" if not und else f"for {len(clear)} of the 7 stars") + (f", weakly for {len(weak)}" if weak else "")
al = {"f": "f", "432-f": "leans to alias", "undecided": "undecided"}; main = lambda t: max((c for c in C if c["tic"] == t and c["f"] in good[t]), key=lambda c: c["amp_ppm"])
rows = "\n".join(f"| {nm(t)} (TIC {t}) | {S[t]['published_type'] or 'none'} | {S[t]['index_5200_mmag']} | {S[t]['Tmag']} | {', '.join(f'{f:.2f}' for f in good[t])} | {1440 / main(t)['f']:.1f} | {1440 / (432 - main(t)['f']):.1f} | {main(t)['amp_ppm']:.0f} | {', '.join(map(str, main(t)['sectors']))} | {ps(main(t)['p'])} |" for t in OKS)
o = lambda t, f: next(q for q in NB[str(t)]["freqs"] if abs(q["f"] - f) < .005); mo = ru(LEAD, main(LEAD)["f"]); dark = [(int(t), s["sector"]) for t, v in PT.items() for s in v["sectors"] if "no starlight" in s.get("note", "")]
SM = sys.argv[4]; SR = J("simbad_refs.json") if SM == "partial" else None
if SR:  # partial: the control and the lead complete, the other six failed; a title on pulsation would change the claim, so stop
    lr = SR[str(LEAD)]["refs"]; assert SR["control"]["n"] == int(SR["control"]["nbref"]) and len(lr) == int(SR[str(LEAD)]["nbref"]) and all(SR[str(t)] == "FAIL" for t in SIX), "simbad_refs.json is not the partial case"
    assert not [t for b, t in lr if re.search(r"pulsat|oscillat|roAp|asteroseism|variab", t, re.I)], "a SIMBAD title mentions pulsation: rewrite the claim"
sim = {"read": "SIMBAD's reference lists, ", "unread": "", "partial": ""}[SM]; unr = {"read": "", "unread": " The reference lists in SIMBAD could not be read.", "partial": f" The reference lists in SIMBAD could be read only for {nm(LEAD)} ({len(lr) if SR else 0} papers, none on pulsation by title)."}[SM]
srl = f"SIMBAD reference lists (simbad_refs.py, simbad_refs.json; the control 3C 273 returned all {SR['control']['n']}): {nm(LEAD)} has {len(lr)}, none with pulsation or variability in its title: {'; '.join(f'{b} "{t.rstrip(".")}"' for b, t in lr)}. The other six failed (time-outs; the mirror at simbad.cfa.harvard.edu was then dropped for 6 h, and the CDS server answered 404).\n" if SR else ""; nck = {"read": "", "unread": "SIMBAD reference lists (the service failed), ", "partial": "SIMBAD reference lists of the six (the service failed), "}[SM]; A2T = 363650701; BIN = 372047247; DS = 458559912; sl = F[str(BIN)]["rotation"]["P_days"]; url = "" if sys.argv[2] == "-" else f"\nCode and history: {sys.argv[2]}"
page = f"""---
id: roap-tess-200s-gaia-ap
name: 'A candidate roAp star, TYC 1881-72-1, and six rapidly pulsating Ap candidates in TESS 200-second images'
short_description: 'One Ap star with a regular ladder of fast pulsations, and six Gaia-selected Ap candidates that also pulsate rapidly'
claim: '{nm(LEAD)} (TIC {LEAD}), a published Ap star, pulsates at {len(L)} frequencies between {L[0]:.1f} and {L[-1]:.1f} cycles per day (periods {1440 / L[-1]:.1f}-{1440 / L[0]:.1f} min) in TESS 200-second data and is a new candidate rapidly oscillating Ap (roAp) star. Six more stars are rapidly pulsating photometric Ap candidates ({min(six):.1f}-{max(six):.1f} per day). Gaia DR4 puts them in its classes of chemically peculiar variables, but none has a published Ap type ({"; ".join(typed)}; none for the others), and their 5200 A index lies only {min(idx):.0f}-{max(idx):.0f} mmag above normal stars, which scatter by 5.9 mmag (measured in our target selection). Every signal is in two or more sectors. Several of the six may be fast pulsators of other kinds (delta Scuti stars, close binaries), and {nm(LEAD)} has a {float(sb["period"]):.0f}-day orbit in Gaia DR4, so its companion could be the pulsator. Each frequency f could instead be 432 - f; a test with planted signals favours f {ALS}. We found no earlier report of these pulsations.{unr} No new spectra were taken.'
claim_type: candidate-detection
status: candidate
kind: variable-star
moving: false
discoverer: '@lbillings-pixel with Claude (Anthropic)'
discovered_date: '2026-12-20'
viewer: figure
images:
  figure: findings/assets/roap-tess-200s-gaia-ap/spectra.webp
  figure_caption: 'Power divided by local noise, summed over sectors, for the seven stars. Dashed: search threshold. The label marks the strongest peak'
coords:
  ra_deg: {float(S[LEAD]["ra"]):.5f}
  dec_deg: {float(S[LEAD]["dec"]):.5f}
identifiers:
{chr(10).join(f"- '{nm(t)} (TIC {t})'" for t in OKS)}
summary_rows:
- label: Search
  value: '{N} Gaia-selected Ap candidates outside the Renson catalogue, with no faster TESS data'
  dim: '{I("sectors_used")} QLP light curves; cuts fixed beforehand'
- label: Outcome
  value: '{len(OKS) + len(OUT)} stars passed the search cuts; {len(OKS)} also passed the position and prediction rules'
- label: Controls
  value: '{g1[2]} of {g1[1]} testable known roAp stars recovered ({g1[0]} tried)'
  dim: 'shuffled data: {sum(int(s["null1_fast"]) > 0 for s in used)} and {sum(int(s["null2_fast"]) > 0 for s in used)} detections in {N} stars; this cannot test instrumental signals'
- label: Sensitivity
  value: '{", ".join(str(RC[a]["repeat_pct"]) + "%" for a in ("40", "80", "160"))} of injected signals of 40, 80 and 160 ppm passed the repeat test'
  dim: 'detected at least once: {", ".join(str(RC[a]["single_pct"]) + "%" for a in ("40", "80", "160"))}'
credit:
  found_by: '@lbillings-pixel with Claude (Anthropic)'
  measured_by: '@lbillings-pixel with Claude (Anthropic)'
  observed_by: 'NASA TESS; QLP light curves (MIT) and TESScut images from MAST; ESA Gaia'
data:
  survey: TESS full-frame images, 200 s
  release: 'QLP light curves and TESScut pixels, sectors 56-111; Gaia DR3 spectra and DR4 variability classes'
reproduce:
  command: python verify.py attachments entry.md
---

## Result
| Star | Published type | 5200 A index (mmag) | Tmag | Frequencies (1/d) | Period (min) | Alias period (min) | Amplitude (ppm) | Sectors | p |
|---|---|---|---|---|---|---|---|---|---|
{rows}

Period, amplitude and p are for the strongest frequency. p is the chance of so high a peak at one given frequency in noise; the cut was 1e-8. None of the seven has a significant peak at 10-60 per day, where delta Scuti stars usually pulsate.

## Evidence
- **{nm(LEAD)}:** its six detected frequencies form a ladder with steps of {", ".join(f"{g:.2f}" for g in gaps)} per day. Such alternating steps are typical of roAp stars. We noticed this after the search. (The lowest, {lad[0]:.2f}, fails our position rule and is not claimed.)
- **All seven:** the signals reappear in our own photometry of the TESS pixels, within one pixel (21 arcsec) of the star, with no brighter or closer Gaia star able to cause them. This holds with positions measured from the star's own image and an error floor of {P2["controls"]["floor_arcsec"]} arcsec per axis, set by {P2["controls"]["n_points"]} detections of {P2["controls"]["n_stars"]} known roAp stars.

## Caveats
- **Class.** Only {nm(LEAD)} has a published Ap type (LAMOST; Shang et al. 2022); whether it was in the sample of Rolo et al. is open (see Prior work). The other six need spectra. {len(OKS) + len(OUT)} stars passed the repeat test, which is many for a rare class; the likeliest reason is that several are fast pulsators of other kinds.
- **{nm(LEAD)} is a binary:** Gaia DR4 gives a {float(sb["period"]):.1f}-day orbit (significance {float(sb["significance"]):.1f}). A companion could be the pulsator. Its main signal lies {p2(LEAD, main(LEAD)["f"])["offset_arcsec"]} arcsec from the star's image (error {p2(LEAD, main(LEAD)["f"])["err_arcsec"]} per axis).
- **Possible delta Scuti stars:** {nm(DS)} has the slowest signal ({good[DS][0]:.2f} per day). In {nm(BIN)} the step of {good[BIN][2] - good[BIN][1]:.2f} per day between its two highest frequencies equals twice the orbital frequency of its candidate 3.710-day ellipsoidal orbit (Green et al. 2023): the pulsator is probably a tidally distorted star in a close binary, and a delta Scuti star is likelier than an Ap star.
- **{nm(A2T)}** was kept by a rule we changed after seeing the result. Our committed test needed its signal in sector 100, but that cutout contains no starlight, so we stopped counting such sectors.
- **Limits of the tests:** shuffled data test chance peaks, not instrumental ones. The alias test and the position floor were added after a review, not committed beforehand.

## Not claimed
- {nm(233273543)} failed its prediction test: 84.34 per day is absent from three unused sectors (p = {pt(233273543):.2f}).
- {", ".join(nm(t) for t in OUT if t != 233273543)}: a neighbouring star fits the signal's position as well or better. The 132.95 per day signal of {nm(358406226)} did pass its prediction test (p = {e(pt(358406226))}).

## Follow-up by others
Owen Colegrove (@emrgnt-cmplxty) [found the signal of BD+30 4868 again](https://skydex.org/przybylski-pattern-stars-that-flicker) in the same TESS data (29 December 2026) and credits its discovery to this entry. We had set the star aside because of its position. Colegrove's test, with two frequencies in two sectors, puts the signal on the star and not on the faint neighbour; a second, simpler test there could not tell. We have not repeated either, so BD+30 4868 stays outside our seven, but it is a better candidate than we thought.

TYC 9274-1775-1, one of our seven, has nearly the same frequency (132.30 per day against 132.28), which could mean a fault of the camera. The two stars were observed in different sectors, and Colegrove finds no excess at the two rates of BD+30 4868 in 262 ordinary stars.

CD-27 15294 (TYC 6932-1079-1), in which we found no rapid pulsation, is one of [60 stars](https://skydex.org/sixty-stars-pattern-przybylskis-star) whose Gaia spectra show the pattern of Przybylski's Star, by the same author. The results above are unchanged and use our data only.

## Prior work
No earlier report of rapid pulsation in {sim}VSX, the full texts of {len(RS["full_texts_read"])} roAp papers (listed in details.md), VizieR catalogues of peculiar stars, arXiv metadata, the Zenodo magnetic-star lists (by position), or Skydex with its open PRs (2026-12-20).{unr} Searches of Zenodo and GitHub by name were weak: the Zenodo control search also found nothing. VSX lists {nm(386748723)} as {VX["386748723"]["vsx_type"]}, copied from Gaia DR3's mixed class; that is not a report of rapid pulsation. Rolo et al. (2026, arXiv 2604.19255) searched the LAMOST Ap stars of Hümmerich et al. (2020) and Shi et al. (2020) in the same 200-second images and named four new roAp stars. Their full text names {"none of these seven" if not any(any(v.values()) for v in RS["stars"].values()) else "some of these seven"} and gives no target list. Our selection removed the Hümmerich stars; we did not check Shi et al. (2020). This search extends our entry roap-tess-200s-renson; other Skydex entries on roAp stars are credited in details.md.

## Reproduce
attachments/details.md has every test, failure, amendment and source not checked. Cuts were committed before any target light curve was read (commit {sys.argv[3]}). `python verify.py attachments entry.md` checks the numbers.
{url}
"""
def drow(c):
    r, q = ru(c["tic"], c["f"]), o(c["tic"], c["f"]); rv = min((b for b in q["neighbours"] if b["needed_fraction"] < 1), key=lambda b: b["sigma"], default=None); px = next(v["p"] for v in PX[str(c["tic"])]["combined"] if abs(v["f"] - c["f"]) < .005)
    n2 = p2(c["tic"], c["f"]); ok2 = all(p2(c["tic"], c["f"], k)["within_21arcsec"] and p2(c["tic"], c["f"], k)["no_rival"] for k in ("fit", "3arcsec", "2fit"))
    return f"| {nm(c['tic'])} | {c['f']:.2f} | {c['amp_ppm']:.0f} | {ps(c['p'])} | {ps(c['p_without_best'])} | {ps(px)} | {r['offset_arcsec']} ± {r['err_arcsec']} | {r['target_sigma']} | {'none' if rv is None else str(rv['sigma']) + ' (needs ' + format(100 * rv['needed_fraction'], '.1f') + '%)'} | {n2['offset_arcsec']} ± {n2['err_arcsec']} | {'yes' if ok2 else 'no'} | {'yes' if r['passes'] and c['tic'] in OKS else 'no'} |"
nl = "\n"
det = f"""# Details: rapid pulsation in Gaia-selected Ap candidates (TESS, 200 s)
Generated by make_page.py from the attached tables.

## Sample
{len(J("sample.json"))} stars: Gaia DR4 variability class ACV, CP or SXARI, G < 13, BP-RP 0.17-0.5, a 5200 A index more than 10 mmag above normal stars, Gaia temperature below 8800 K or missing, not in the Renson or LAMOST DR4 magnetic-star lists, no 2-min or 20-s TESS data. {len(S)} have a TIC match, {N} a usable light curve. {I("sectors_listed", S.values()) - I("sectors_downloaded", S.values())} of {I("sectors_listed", S.values())} expected light curves were not available. Normal stars pass the index cut now and then, so some targets are not Ap stars.

## Every repeated detection
| Star | Frequency (1/d) | Amplitude (ppm) | p, search | p without best sector | p, own pixel photometry | Offset (arcsec, error per axis) | Target, sigma | Nearest possible rival, sigma | Offset from star image, with floor | Position rules still pass | Claimed |
|---|---|---|---|---|---|---|---|---|---|---|---|
{nl.join(drow(c) for c in sorted(C, key=lambda c: (c['tic'] not in OKS, c['tic'], c['f'])))}

A rival is a Gaia star that could make the signal by varying less than 100%. The frozen rule rejects a frequency if a rival is brighter than the target or fits the position as well. A star is claimed if one of its frequencies passes.
The frozen offsets were measured from the median of planted signals, which lies a few arcsec from the centroid of the star's image, and their errors (scatter of planted signals only) were too small (review r1). Amendment A5 measures from the star-image centroid and adds an error floor per axis that gives reduced chi-square 1 for {P2["controls"]["n_points"]} detections of {P2["controls"]["n_stars"]} known roAp stars (without a floor: chi-square {P2["controls"]["chi2_no_floor"]} for {P2["controls"]["dof"]} degrees of freedom); the floor is {P2["controls"]["floor_arcsec"]} arcsec. "Still pass" means the 21-arcsec and rival rules pass with that floor, with 3 arcsec and with twice the floor. The claim follows the frozen rules. Peaks seen in one sector only, or not repeated, are in classes.json (class B) and are not claimed. {nm(309472493)} was rejected as a delta Scuti star.

## Prediction test in unused sectors (frequencies committed first)
| Star | Frequency | p in unused sectors | Outcome |
|---|---|---|---|
{nl.join(f"| {nm(int(t))} | {', '.join(format(f, '.2f') for f in J('prediction.json')[t]['frequencies'])} | {', '.join(ps(c['p']) if c['p'] < .01 else format(c['p'], '.2f') for c in v['combined']) or '-'} | {'no starlight in the only unused sector: untestable' if not v['combined'] else 'found' if v['combined'][0]['p'] < 1e-3 else 'not found: removed'} |" for t, v in PT.items())}

Sectors without starlight (median flux below 100 e/s): {"; ".join(f"{nm(t)} sector {s}" for t, s in dark)}. That rule was written after the result (amendment A2). Under the rule as first committed, {nm(A2T)} would have been removed.

## Alias: f against 432 - f (exploratory)
Gain in log likelihood for f over 432 - f, summed over the star's frequencies. The statistic depends on frequency, so (amendment A4, after review r1) each star's frequencies were fitted and removed per sector and the same amplitudes planted back, with random phases, at the same frequencies ("f true") or at 432 minus them ("alias true"), {len(AL[str(LEAD)]["planted_f"])} sets of each. Decided only if the value lies in one range and not in the other.

| Star | Value | Planted, f true | Planted, alias true | Verdict |
|---|---|---|---|---|
{nl.join(f"| {nm(t)} | {a['dlnL']} | {min(a['planted_f'])} to {max(a['planted_f'])} | {min(a['planted_alias'])} to {max(a['planted_alias'])} | {al[a['verdict']]}{' (ranges overlap: weak)' if t in weak else ''} |" for t in OKS for a in [AL[str(t)]])}

The first version (A3) planted signals 4-30 per day away from the star's frequencies and left {sum(F[str(t)]["alias"]["verdict"] != "f" for t in OKS)} stars undecided; its values are in followup.json. The alias does not change whether a star pulsates rapidly, only the period.{(" For " + " and ".join(nm(t) for t in OKS if min(AL[str(t)]["planted_alias"]) > 0) + ", signals planted at the alias also give positive values, which we cannot explain; the verdict rests on the planted ranges, not on the sign.") if any(min(AL[str(t)]["planted_alias"]) > 0 for t in OKS) else ""}

## Frequencies shared between stars
{nl.join(f"- {nm(a['tic'])} {a['f']:.2f} and {nm(b['tic'])} {b['f']:.2f} per day (class A in both)." for i, a in enumerate(C) for b in C[i + 1:] if a["tic"] != b["tic"] and abs(a["f"] - b["f"]) < .05) or "None within 0.05 per day."}
{nm(A2T)} also has further significant peaks close to 132.30 per day (followup.py): {", ".join(f"{p['f']:.3f}" for p in F[str(A2T)]["peaks"] if .01 < abs(p["f"] - 132.30) < .2)}, with amplitudes that change from sector to sector. They may be amplitude or frequency modulation, rotational splitting or instrumental; we did not test which.
An instrumental signal shared by several light curves could look like this. The sectors of each star are in classes.json; we did not test a stack of all light curves for a common peak.

## Slow variation and side lobes (exploratory, after the results)
| Star | Strongest slow period (d) | Frequency | Chance of side lobes at -2, -1, +1, +2 |
|---|---|---|---|
{nl.join(f"| {nm(t)} | {F[str(t)]['rotation']['P_days']} | {f} | {', '.join(str(v[h][1]) for h in ('-2', '-1', '+1', '+2'))} |" for t in OKS for f, v in F[str(t)]['lobes'].items())}

Periods above about 10 days are unreliable in 27-day sectors{"; " + " and ".join(nm(t) for t in OKS if F[str(t)]["rotation"]["P_days"] == F[str(LEAD)]["rotation"]["P_days"]) + f" give the same {F[str(LEAD)]['rotation']['P_days']} days, which suggests an instrumental origin" if sum(F[str(t)]["rotation"]["P_days"] == F[str(LEAD)]["rotation"]["P_days"] for t in OKS) > 1 else ""}. The side-lobe chances are biased low: the random comparison offsets skip the peak's own window, where leftover power is higher. None of this table is used for a claim. {nm(BIN)}: {sl} days is half the 3.710-day orbital period of Green et al. (2023, MNRAS 522, 29), as expected for a tidally distorted star.

## Gaia DR4 non-single-star solutions
| Star | Type | Significance | Period (d) |
|---|---|---|---|
{nl.join(f"| {nm(int(n['tic']))} | {n['solution_type']} | {float(n['significance']):.1f} | {(format(float(n['period']), '.1f') + ' ± ' + format(float(n['period_error']), '.1f')) if n['period'] else '-'} |" for n in NS if int(n['tic']) in OKS)}

## Controls
Ten known roAp stars, chosen by a fixed rule: {g1[1]} should exceed five times the noise and {g1[2]} of those were recovered. The same code recovered 28 of 32 in our earlier entry. Injected signals of 40, 80 and 160 ppm: {", ".join(f"{RC[a]['single']}" for a in ("40", "80", "160"))} of {RC["40"]["n"]} stars detected at least once, {", ".join(f"{RC[a]['repeat']}" for a in ("40", "80", "160"))} passed the repeat test (recall.py).
Shuffled light curves test chance peaks only; an instrumental signal shared by many light curves would survive shuffling, and we did not test for one.

## Prior work
Other Skydex entries on roAp stars: BPS CS 22959-0126 (@woshuajolk), three stars by @SinatrasC, TYC 9263-765-1 (@0100001001101111), UCAC4 301-056063 (@Belzedar94), and our roap-tess-200s-renson. The Ap type of {nm(LEAD)} is from Shang et al. (2022, ApJS 259, 63). VSX lists {nm(386748723)} with type "{VX["386748723"]["vsx_type"]}", copied from the Gaia DR3 class "{VX["386748723"]["dr3_class"]}"; that mixed class names no single type and is not a report of rapid pulsation. Zenodo 25099199 lists 366 magnetic-star candidates chosen in a similar way; none of the seven is among them.
Full texts read (arXiv): {", ".join(RS["full_texts_read"])}. In Rolo et al. (2604.19255; rolo_search.json) none of the seven, by TIC number or name, and none of their frequencies appears; the {RS["n_tic_numbers"]} TIC numbers it gives are other stars. Their sample (quoted): "{RS["sample_sentence"]}"
The 5.9 mmag scatter of the 5200 A index was measured on 510 normal stars in the target selection, before this run (the selection report, not attached).
{srl}Not checked: {nck}whether the lead is in Shi et al. (2020), the target tables of Holdsworth 2021 and 2024, and Paunzen & Prisegen 2022, GALAH directly, ADS, Hugging Face, ExoFOP, TNS.

## Amendments (full text in prereg.md)
A1 (predictions) came before any pixel data. A2 (no-starlight rule) came after the prediction test was seen. A3 (follow-up tests) came after all detections. A4 (alias test at the stars' own frequencies), A5 (positions from the star image, error floor from known roAp stars) and A6 (recall with the repeat test) came after review r1. A7 (text only) came after final review r1, A8 (text only) after final review r2, A9 (full text of Rolo et al. searched) after final review r3, A10 (SIMBAD reference lists, read for the lead only) before final review r4, A11 (text only: the claim's SIMBAD sentence reworded so the front matter is valid YAML) after it. None changed the search cuts or the frozen claim rules.

verify.py does not recompute the pixel photometry, positions, alias test, side lobes or Gaia values from raw data; it checks them against the attached tables.
"""
Path(sys.argv[5]).write_text(page, "utf8", newline="\n"); Path(sys.argv[6]).write_text(det, "utf8", newline="\n"); print(len(page.split("---\n", 2)[2].split()), "words in the body;", len(det.split()), "in details.md")
