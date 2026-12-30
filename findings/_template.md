---
id: example-finding-001
name: Example Object Name
batch_count: null          # Optional integer >= 2 for catalog/batch submissions (renders e.g. "Lead Object + 999"); anything shown in images.cutout(s) must also appear in the graph/viewer
short_description: "Plain-English one-liner shown under the title (e.g. '600 km dwarf planet twice as far as Pluto')"
claim: One-sentence statement of the finding
claim_type: new discovery  # e.g. new discovery, link, recovery, precovery, confirmation, null-result
kind: unknown              # pick one from "Which one fits your find" in report-astro-discovery.md, or write your own if none fits (leave out "candidate")
# uat:                     # Optional (recommended): 1-4 Unified Astronomy Thesaurus (UAT) concepts or numeric IDs (https://vocabs.ardc.edu.au/viewById/119)
#   - Trans-Neptunian objects
#   - Dwarf planets
moving: false              # set true for Solar System bodies so dedup uses a wider cone + SkyBoT at epoch_mjd
# hunt: <hunt-id>          # Optional: if targeting an open hunt from skydex.org/hunts.txt, adds the Hunt badge & link
# withdrawn: true          # Optional: set only if withdrawing a previously published entry

# Shown prominently at the top of the skydex.org/<id> viewer card
# For co-authors, include each GitHub handle inline so every author gets credited on skydex.org/u/<handle>:
#   discoverer: "Alice Smith (@alice), Bob Jones (@bob)"
discoverer: "Your Name (@github-handle)"
discovered_date: "YYYY-MM-DD"

# To make the graphic, copy a recipe from "Make the graphic" in report-astro-discovery.md.
# Declare the right-hand panel for skydex.org/<id> (cutout goes on the left automatically):
#   solar-orbit  -> 3D Solar System view: single orbit (viewer_data.el + obs_jd), multi-orbit batch (viewer_data.orbits or viewer_data.orbits_file CSV/JSON), unlinked dots (viewer_data.dots), or any combination
#   data-plot    -> real measured graph: light curve, SED, spectrum, residuals (run scripts/chart.py, which fills in viewer_data.plot for you)
#   sky-cutout   -> real telescope plate(s) only (auto-fetches PS1 / Legacy DR10 / DSS2 / unWISE from coords)
#   sky-map      -> Mollweide all-sky footprints & points (viewer_data.sky_map, with points as ra and dec)
#   figure       -> author-supplied compressed PNG/WebP/SVG figure (supply images.figure <= 150 KB)
viewer: data-plot

# Optional — detection cutout & figure images (strongly encouraged when survey rules allow!)
# Compress to 512x512 WebP q=82 or JPEG q=85 (<= 150 KB) under findings/assets/<id>/
# If cutout is omitted, skydex automatically fetches a live public cutout from coords.
images:
  cutout: null             # e.g. "findings/assets/example-finding-001/cutout.webp" (upload clean pixels; Skydex draws a native center crosshair when moving: false)
  cutout_label: null       # e.g. "DECam r-band · 2025-07-02 (N up, E left)"
  # cutouts:               # Optional multi-epoch sequence; for moving: true, pass per-frame native crosshair: [x, y] in 0..1 (or { ra_deg, dec_deg })
  #   - src: "findings/assets/example-finding-001/epoch1.webp"
  #     label: "2025-07-02 · r"
  #     crosshair: [0.50, 0.50]
  # crosshair: true        # Defaults to true when moving: false, false when moving: true; accepts bool, [x, y] in 0..1, or { ra_deg, dec_deg }
  fov_arcsec: 36           # Angular width of cutout in arcseconds
  survey: auto             # auto | ps1 | legacy | dss2 | unwise (used when cutout is null)
  blink_surveys: []        # e.g. ["dss2", "ps1", "legacy", "unwise"]
  scale_label: null        # e.g. '10" (~14,000 AU)'
  figure: null             # Optional compressed figure for viewer: figure (<= 150 KB)
  figure_caption: null

# Optional — omit or leave null if the finding is not a single sky point (e.g. region null, GW event, catalog study)
coords:
  ra_deg: null             # ICRS Right Ascension in degrees (0..360)
  dec_deg: null            # ICRS Declination in degrees (-90..+90)
  epoch_mjd: null          # Observation MJD (used for moving-object lookup at epoch)

# Optional — any catalog IDs, designations, or aliases (list of strings OR any key: value map)
identifiers: []            # e.g. ["Gaia DR3 123...", "TIC 456...", "PSR J...", "AT 2026...", "NGC ..."]

# Optional — compact key/value rows displayed directly in the skydex.org/<id> ledger card
summary_rows: []
#  - label: period
#    value: "3.5247 d"
#    dim: "±0.0001 d"

# Optional — structured viewer payload (see report-astro-discovery.md for fields per viewer)
viewer_data: {}

# Optional — attach reproducible scripts, notebooks, and derived result tables under findings/code/<id>/
# Keep each file <= 500 KB (no raw FITS/Parquet/NPZ or compiled binaries; scrub hardcoded local paths).
reproduce:
  command: null            # e.g. "python3 findings/code/example-finding-001/analyze.py"
  files: []
  #  - path: findings/code/example-finding-001/analyze.py
  #    label: Core calculation & control checks
  #  - path: findings/code/example-finding-001/astrometry.psv
  #    label: Optional ADES PSV/XML astrometry (for Solar System finds, public data only)
  #  - path: findings/code/example-finding-001/results.json
  #    label: Derived summary table or catalog (<= 500 KB)
  repo: null               # Optional external repo URL pinned to a commit/tag
  data_inputs: null        # Public archive query or dataset reference for large raw inputs

credit:
  observed_by: ""
  measured_by: ""
  found_by: ""

data:
  survey: ""
  release: ""
  usage_rules: ""

known_check:
  date: "YYYY-MM-DD"
  sources: []
  result: ""

reported_to: "not yet"     # authority, date, submission ID, or "not yet"
---

## Plain-language summary
2 sentences (AstroBites style): explain what was found and why it matters to a curious non-specialist without dumbing it down.

## Introduction
1-2 sentences: the scientific question or context and why this target stands out.

## Methods
2-3 sentences: the public datasets, key selection/analysis steps, and primary control or null check. Put full scripts, p-value grids, and catalogs in `findings/code/<id>/`—never paste SHA256 hashes or raw pipeline logs here.

## Results
2-3 sentences (plus an optional compact key-numbers table): main measured quantities with uncertainties and physical interpretation.

## Discussion
2-3 sentences: main caveats or alternative explanations, anything dropped/left out, and the single decisive observation or check that would confirm or refute this.
