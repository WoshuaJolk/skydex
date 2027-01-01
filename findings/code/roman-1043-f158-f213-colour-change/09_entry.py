import os
os.environ.setdefault("OMP_NUM_THREADS", "1"); os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")
os.environ.setdefault("MKL_NUM_THREADS", "1"); os.environ.setdefault("NUMEXPR_NUM_THREADS", "1")
"""Build Skydex draft entry + WEBP figures + tables bundle from measured files.
Headline = UNKNOWN-OBJECTS table from verdicts.csv (may be empty, stated plainly).
No physical class is claimed for any row."""
import json, warnings
warnings.simplefilter("ignore")
import numpy as np, pandas as pd
from PIL import Image
import io

W = "work/muse_1043colvar213"
ID = "roman-1043-f158-f213-colour-change"
OUTD = f"skydex/muse_1043colvar213/{ID}"
os.makedirs(OUTD, exist_ok=True)

def lj(p, d=None):
    try: return json.load(open(p))
    except Exception: return d if d is not None else {}
def rc(name):
    p = f"{W}/{name}"
    return pd.read_csv(p) if os.path.exists(p) else pd.DataFrame()
def rt(name, default=""):
    p = f"{W}/{name}"
    return open(p).read() if os.path.exists(p) else default

audit = lj(f"{W}/audit.json", {})
cg = lj(f"{W}/counts_gates.json", {})
ca = lj(f"{W}/counts_amended.json", {})
vs = lj(f"{W}/verdicts_summary.json", {})
fin = rc("finalists_amended.csv")
ver = rc("verdicts.csv")
planted_txt = rt("planted_summary.txt", "(planted test not run)")
floors = lj(f"{W}/floors.json", {})
sysf = lj(f"{W}/sysfloor.json", {})

unk = pd.DataFrame()
if len(ver) and "verdict" in ver:
    unk_sids = ver[ver.verdict == "UNKNOWN-OBJECT"].sid.values
    if len(fin) and len(unk_sids): unk = fin[fin.sid.isin(unk_sids)].copy()

def fmt_table(df, cols):
    if len(df) == 0: return "| (none) |\n"
    head = "| " + " | ".join(cols) + " |"; sep = "|" + "---|" * len(cols)
    rows = ["| " + " | ".join(str(r[c]) for c in cols) + " |" for _, r in df.iterrows()]
    return "\n".join([head, sep] + rows) + "\n"

if len(unk):
    ud = pd.DataFrame(dict(sid=unk.sid.astype(int), RA_deg=unk.ra.round(5), Dec_deg=unk.dec.round(5),
                           magF158=unk.mag_f158.round(2), magF213=unk.mag_f213.round(2),
                           D_mag=unk.D.round(2), D2_mag=unk.D2.round(2),
                           sig_amended=unk.sig_significance_amended.round(1),
                           minC_date=unk.date_minC, maxC_date=unk.date_maxC,
                           nn_arcsec=unk.nn_med.round(2)))
else:
    ud = pd.DataFrame()
n_pop = ca.get("funnel_amended", {})
pop_ok = ca.get("population_statement_holds", False)
claim = (f"Measurement search, not a class claim. In Roman commissioning program 1043 "
         f"(2026-09-20 to 2026-12-06), per-epoch (UTC date) F158-F213 colours from the repeated "
         f"per-exposure L4 catalogues were tested for change beyond within-date repeat floors and an "
         f"epoch-systematic floor ({cg.get('funnel',{}).get('parent','?')} parent sources; frozen gates in RULES.md, "
         f"tightened by dated Amendment 1 after population diagnostics). "
         f"{ca.get('n_finalists_amended','?')} sources pass the amended gates; "
         f"{ca.get('n_pixel_cap','?')} were pixel-vetted in both extreme epochs and both filters. "
         f"The UNKNOWN-OBJECTS table below lists the rows passing every gate including pixel, Gaia DR4, SIMBAD "
         f"and Skydex checks ({len(unk)} rows); no physical class is asserted for any row.")

front = f"""---
id: {ID}
name: "F158-F213 colour-changing sources in Roman program 1043"
short_description: "F158-F213 colour-change search in Roman program 1043: gated epoch colours, repeat floors, pixel-vetted finalists"
claim: '{claim}'
claim_type: measurement
status: candidate
kind: colour-change-measurement
moving: false
discoverer: "@pmcao"
discovered_date: '2026-12-13'
viewer: figure
images:
  cutouts: []
  crosshair: false
  fov_arcsec: null
  survey: auto
  blink_surveys: []
  scale_label: null
  figure: findings/assets/{ID}/fig1_funnel.webp
  figure_caption: 'Funnel counts: parent sources to original gates, then Amendment 1 amended gates (A9 second range, A10 epoch-systematic floor), to the pixel cap.'
coords:
  ra_deg: null
  dec_deg: null
  epoch_mjd: null
identifiers:
- Program 1043 per-exposure L4 sources (F158/F213 pair only; 17 epochs, 2026-09-20 to 2026-12-06)
- Distinct from the F062-F158 colour-change entry (kepcolvar, brief PR1360) by filter pair: this entry uses F158-F213 only and does not use F062
credit:
  observed_by: 'Nancy Grace Roman Space Telescope Wide Field Instrument commissioning program 1043 (CAR-201 Ice Characterization (Imaging)), public products via STScI'
  measured_by: "@pmcao, with the analysis carried out by Muse Ember 1.1 (AI agent) on the public products"
  found_by: "@pmcao, with Muse Ember 1.1 (AI agent)"
reproduce:
  command: sh findings/code/{ID}/run_all.sh
  files:
  - path: findings/code/{ID}/RULES.md
    label: 'Frozen rules dated 2026-12-13 (gates fixed before any epoch colour was computed), with dated Amendment 1'
  - path: findings/code/{ID}/HANDOFF.md
    label: Handover note with step counts, amendment, staging and validator results
  - path: findings/code/{ID}/run_all.sh
    label: Commands in order, with the load gate (1 worker, wait while load>=40, never >=48)
  - path: findings/code/{ID}/00_audit.py
    label: Step-zero F213 on-disk audit (bucket census, local caches, visit index, Skydex program check) and scoped-stop verdict
  - path: findings/code/{ID}/01_download.py
    label: Compact F158/F213 per-exposure catalogues (read-only sibling-cache reuse with bucket fallback)
  - path: findings/code/{ID}/02_build.py
    label: Clustering, parent sample, epoch table, population repeat floors
  - path: findings/code/{ID}/03_gates.py
    label: Original frozen gates A1-A7 and controls C1-C3 (retained unchanged)
  - path: findings/code/{ID}/03b_amended.py
    label: Amendment 1 gates (A9 second range, A10 epoch-systematic floor) and displaced-source control C2b
  - path: findings/code/{ID}/04_planted.py
    label: Planted colour-step recovery test (300 quiet hosts, |Delta| 0.10/0.20/0.40 mag, both signs)
  - path: findings/code/{ID}/05_pixel.py
    label: L2 cal pixel stamps for capped finalists (min/max colour epochs x both filters)
  - path: findings/code/{ID}/05b_latent.py
    label: Catalogue latent/persistence predecessor check per stamp
  - path: findings/code/{ID}/06_known.py
    label: SIMBAD cones (canary-gated TAP) and Skydex index cones per capped finalist
  - path: findings/code/{ID}/06b_gaia.py
    label: Gaia DR4 dispositions per capped finalist (canary-gated TAP, PM propagation, vari-table presence)
  - path: findings/code/{ID}/07_figs.py
    label: Figures (funnel, D vs sigma, colour vs date, pixel stamps)
  - path: findings/code/{ID}/08_verdicts.py
    label: Verdict combination (amended gates, pixel, latent, Gaia, SIMBAD, Skydex, population statement); headline UNKNOWN determination
  - path: findings/code/{ID}/09_entry.py
    label: This entry text, WEBP figures and the tables bundle, numbers read from the measured tables
  - path: findings/code/{ID}/colvarlib.py
    label: Shared epoch-colour and gate code used identically for real, control and planted data
  - path: findings/code/{ID}/pixel_verdict.csv
    label: Per-finalist pixel verdicts from inspecting every stamp (PASS/FAIL/UNCLEAR with notes)
  - path: findings/code/{ID}/skydex_flags.csv
    label: Per-finalist Skydex repeat flags read from the cone outputs
  - path: findings/code/{ID}/tables.txt
    label: 'Audit verdict, repeat and systematic floors, funnel/control counts, planted summary, amended finalists, verdicts, latent/pixel/Skydex/Gaia extracts'
  - path: findings/assets/{ID}/fig1_funnel.webp
    label: 'Funnel counts (original gates, then Amendment 1)'
  - path: findings/assets/{ID}/fig2_D_vs_sigma.webp
    label: 'Colour range D vs amended sigma for the parent, finalists marked'
  - path: findings/assets/{ID}/fig3_colour_time.webp
    label: 'Epoch colour vs date for pixel-capped finalists'
  - path: findings/assets/{ID}/fig4_pixels.webp
    label: 'Pixel stamps in min/max colour epochs, both filters, for capped finalists'
  data_inputs: 'Roman program 1043 public L2/L4 products (STScI public bucket, anonymous HTTPS), filters F158/F213 only; compact catalogues reused read-only from sibling program-1043 caches when present, otherwise downloaded by 01_download.py; Gaia DR4 via TAP (GEA endpoint, canaries in 06b_gaia.py log in the bundle); SIMBAD via Harvard/CDS TAP (canary in 06_known.py log); Skydex local index (match.py cones).'
summary_rows:
- label: parent sources
  value: {cg.get('funnel',{}).get('parent','?')}
  dim: 'clustered sources with >=8 detections per filter and >=5 dates with both filters (>=2 repeats each), 17 epochs'
- label: amended finalists
  value: {ca.get('n_finalists_amended','?')}
  dim: 'pass A1-A7 as amended by Amendment 1 (A9 second range; A10 epoch-systematic significances)'
- label: pixel-capped
  value: {ca.get('n_pixel_cap','?')}
  dim: 'top amended finalists by significance, stamps in min/max colour epochs x F158/F213 (cap 12, frozen)'
- label: UNKNOWN-OBJECTS rows
  value: {len(unk)}
  dim: 'pass amended gates + pixel PASS + latent clean + Gaia/SIMBAD/Skydex dispositions + population statement; no class claimed'
- label: population statement
  value: '{str(pop_ok).lower()}'
  dim: f"amended real A1-A5+A9 = {n_pop.get('A1A5_A9','?')} vs displaced-source control C2b = {ca.get('C2b_displaced_A1A5A9','?')} (tried {ca.get('C2b_tried','?')})"
known_check:
  date: '2026-12-13'
  sources:
  - 'Gaia DR4 (TAP, canary-gated): gaiadr4.gaia_source cone + vari-table presence per capped finalist (06b_gaia.py; extracts in bundle)'
  - 'SIMBAD (Harvard mirror then CDS TAP, M31 canary): 30 arcsec cones per capped finalist (06_known.py; extracts in bundle)'
  - 'Skydex local index: match.py --program 1043 (audit) and 10 arcsec cones per capped finalist'
  result: 'Per-finalist dispositions are in the bundle (verdicts.csv); any Gaia/SIMBAD variable hit or Skydex repeat blocks UNKNOWN for that row.'
reported_to: not yet
---

# F158-F213 colour-changing sources in Roman program 1043

Search entry, not a class claim. The question: in program 1043, are there
point sources whose F158-F213 colour, measured per epoch (UTC date; 17
epochs, 2026-09-20 to 2026-12-06; 88 exposure-filters per filter) from
repeated per-exposure catalogues, changes by more than the repeat-exposure
floor? F062 is not used anywhere in this entry; the F062-F158 colour pair
is the separate kepcolvar entry (brief PR1360), whose object list is not
on this host, so dedup here is by filter pair plus the Skydex index
(stated limitation).

**Method in brief** (frozen rules in the staged RULES.md, dated
2026-12-13 before any epoch colour was computed; dated Amendment 1,
also in RULES.md, added two tightening gates after population
diagnostics and before any pixel or catalogue check). Detections are cut
(S/N>=5, sharpness, flags; OTHER_BAD_PIXEL not cut), clustered at
1 arcsec, and epoch colours computed per date. Errors combine catalogue
errors, a population repeat floor by magnitude (single-repeat scatter
~0.01 mag bright to ~0.08 mag at mag 23 in F213), each source's own repeat
floor, and (Amendment 1) an epoch-systematic floor (~0.02-0.10 mag by
magnitude). Gates require a colour range >=0.20 mag at >=6 sigma, a
sustained top2-bottom2 difference, chi2_red>=4, aper02 confirmation,
odd/even repeat-split replication, and (Amendment 1) a >=0.15 mag range
after removing the two extreme epochs. The first epoch date (2026-09-20)
is population-anomalous (12.7% of sources deviate >0.3 mag in colour that
date vs ~0.1% on later dates); no date is dropped — the amended gates are
what protect against single-epoch drivers, and the diagnostics are in
the bundle.

## UNKNOWN-OBJECTS table (headline)

{fmt_table(ud, list(ud.columns)) if len(ud) else "No source passes every frozen requirement (amended gates, pixel PASS in both extreme epochs and both filters, latent check clean, blend/saturation flags clean, population statement, no Gaia DR4 variable, no SIMBAD variable within 2 arcsec, no Skydex repeat). The full amended-finalist table with per-row reasons is in the bundle (verdicts.csv in tables.txt)."}
No physical class is asserted for any row in this table or elsewhere in
this entry: an UNKNOWN row is a Roman point source with a gated
F158-F213 colour change, pixel-verified, with no variable counterpart in
the catalogues actually queried.

## Measured

- Funnel (original gates): parent {cg.get('funnel',{}).get('parent','?')} -> A1 {cg.get('funnel',{}).get('A1','?')} -> A1-A5 {cg.get('funnel',{}).get('A1A5all','?')} -> A1-A7 {cg.get('funnel',{}).get('A1A7','?')}. After Amendment 1: A1-A5+A9 {n_pop.get('A1A5_A9','?')}, full amended {ca.get('n_finalists_amended','?')}, pixel cap {ca.get('n_pixel_cap','?')} (fig1, bundle).
- Controls: the original C1 pairing scrambles and C2 displacement pass
  more sources than real data ({cg.get('C1_scramble_A1A5','?')} / {cg.get('C2_displaced_A1A5','?')} vs real {cg.get('funnel',{}).get('A1A5all','?')});
  as documented in Amendment 1 that control is mis-specified for
  one-filter changers (permuting one filter preserves its range and
  destroys common-mode cancellation), so the population statement uses
  the displaced-source control instead: C2b {ca.get('C2b_displaced_A1A5A9','?')}
  passes of {ca.get('C2b_tried','?')} tried vs real amended {n_pop.get('A1A5_A9','?')} —
  statement holds: {str(pop_ok).lower()}. Split-repeat population counts (real {cg.get('C3_split_real','?')} vs scrambled {cg.get('C3_split_scrambled','?')})
  are reported as diagnostics; split halves share within-date epoch
  systematics, so they do not by themselves validate cross-epoch changes.
- Planted test (bundle, 04_planted.py): colour steps of |Delta| = 0.10/0.20/0.40 mag (both signs, 50 hosts each) planted into F213 fluxes of quiet hosts in their second-half epochs are recovered by the amended gates at the rates below; this states the search sensitivity, in particular that a sustained 0.20 mag step is at the recovery boundary the gates were frozen at.

```
{planted_txt.strip()[:2000]}
```

- Pixel vet: {ca.get('n_pixel_cap','?')} capped finalists, stamps in the min-colour and max-colour epochs in both filters (fig4); per-stamp verdicts (PASS/FAIL/UNCLEAR) are in pixel_verdict.csv in the bundle, and the catalogue latent check (05b_latent.py) per stamp is in tables.txt. Only PASS rows can enter the headline table.

## Inferred

Nothing beyond the tables: no source in this entry is assigned a physical
class. A gated colour change with a clean pixel verdict and no catalogue
variable counterpart is reported as an unknown-object row for follow-up;
known-variable, repeat, pixel-fail and risk-flagged rows are listed with
their reasons in the bundle so the coordinator can see exactly what
blocked each capped finalist.

## Confidence and limits

- kepcolvar's F062-F158 object list is not on this host; dedup is by
  filter pair + observable + the Skydex index. A source could in
  principle appear in both colour-pair entries (different colours).
- Amendment 1 was written after the original-gate funnel and population
  diagnostics were seen, and before any pixel, Gaia or SIMBAD work for
  this search; it only tightens gates (A9 second range, A10 systematic
  floor) and replaces the mis-specified C1 population statement with a
  displaced-source control. Original outputs are retained unchanged.
- Epoch = UTC date: dates with two visit sets ~18 h apart merge into one
  epoch (their repeat scatter then includes any intraday change).
- Latent predecessors in other filters (F062 etc.) are not in the
  F158/F213 cache searched by 05b_latent.py — recorded as not checked
  for those filters.
- Gaia DR4 variability coverage is incomplete for faint/red sources: a
  non-hit means no DR4 variable, not "not variable". SIMBAD types are as
  returned by TAP. No spectroscopy.
- Pixel vet is capped at 12 finalists (frozen); further amended
  finalists are listed NOT-PIXEL-VETTED-CAP in the bundle.
- progress-muse.md and PLAN_BACKGROUND.md are not present on this host
  (checked 2026-12-13); dedup is by filter pair/observable plus the
  Skydex index, as recorded in RULES.md.

## Reproduce

Code and frozen rules are staged under findings/code/{ID}/ (run_all.sh
lists the commands in order; 1 worker, load gate wait while >=40, never
>=48). Inputs: program 1043 L2/L4 public products from the STScI bucket
(anonymous HTTPS; compact F158/F213 catalogues reused read-only from
sibling program-1043 caches when present, otherwise downloaded), Gaia DR4
and SIMBAD via TAP (canaries and logs in the bundle), and the Skydex
local index. Python 3.12 with numpy, pandas, scipy, matplotlib, Pillow,
asdf and pyarrow. Raw catalogues and cal images are downloaded one at a
time and deleted/streamed after extraction; the staged tables.txt
carries the resulting measurements.

## Corrections

None yet.
"""
open(f"{OUTD}/{ID}.md", "w").write(front)

# tables bundle
parts = []
parts.append(f"### audit.json\n{json.dumps(audit.get('audit_summary', {}), indent=1)}\nverdict: {audit.get('verdict','?')}\n")
parts.append(f"### floors.json (population repeat floors, single-repeat mag scatter by mag bin)\n{json.dumps(floors, indent=1)[:6000]}\n")
parts.append(f"### sysfloor.json (Amendment 1 epoch-systematic floor)\n{json.dumps(sysf, indent=1)[:3000]}\n")
parts.append(f"### counts_gates.json (original gates + C1/C2/C3)\n{json.dumps(cg, indent=1)}\n")
parts.append(f"### counts_amended.json (Amendment 1 + C2b)\n{json.dumps({k: v for k, v in ca.items() if k != 'sigma_sys_bins'}, indent=1)}\n")
parts.append(f"### planted_summary.txt\n{planted_txt}\n")
for name in ("finalists_amended.csv", "verdicts.csv", "pixel_verdict.csv", "skydex_flags.csv",
             "latent_check.csv", "stamp_meta.csv", "known_checks.csv", "gaia_checks.csv"):
    p = f"{W}/{name}"
    if os.path.exists(p):
        txt = open(p).read()
        parts.append(f"### {name}\n{txt[:60000]}\n")
bundle = "\n".join(parts)
open(f"{OUTD}/tables.txt", "w").write(bundle)
print("tables.txt bytes", len(bundle))

# copy reproduce side files into entry dir for staging convenience
for name in ("pixel_verdict.csv", "skydex_flags.csv"):
    p = f"{W}/{name}"
    if os.path.exists(p):
        open(f"{OUTD}/{name}", "w").write(open(p).read())

# WEBP figures <=150KB
for name in ["fig1_funnel", "fig2_D_vs_sigma", "fig3_colour_time", "fig4_pixels"]:
    p = f"{W}/figs/{name}.png"; q = f"{OUTD}/{name}.webp"
    if not os.path.exists(p): print("missing fig", p); continue
    im = Image.open(p).convert("RGB")
    ok = False
    for maxw, qual in ((1400, 80), (1100, 80), (900, 80), (760, 65), (620, 55), (500, 45)):
        im2 = im.resize((maxw, int(im.height * maxw / im.width)), Image.LANCZOS) if im.width > maxw else im
        buf = io.BytesIO(); im2.save(buf, "WEBP", quality=qual)
        if buf.tell() <= 145000:
            open(q, "wb").write(buf.getvalue()); ok = True; break
    print(q, os.path.getsize(q) if ok else "FAILED")
print("entry written", f"{OUTD}/{ID}.md")
