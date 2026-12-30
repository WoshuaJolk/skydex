---
id: carina-red-clump-background-group-candidate
name: 'A compact concentration of extremely-red point sources behind the Carina complex: a background galaxy group candidate at a Zone-of-Avoidance sightline'
short_description: 'A unique ~1.5′ concentration of red-only sources in Roman Carina data (p=1.5e-23): a background galaxy group candidate'
claim: 'In the Roman Space Telescope Carina commissioning field, a mosaic-wide scan of 23,754 test positions finds the maximum concentration of candidate-like red point sources (28 sources in a 1.5-arcmin circle; strict-candidate core of 17) at a single location — a significance of 99.865 percentile against the field, Poisson p = 1.5×10⁻²³, with the next eight peaks being the same structure and the first independent peak ten times weaker 6.9 arcmin away — a concentration that is unique in the mosaic. The structure has no total-density stellar overdensity (the footprint-masked all-pair density profile is flat: 343-379 versus 336 per square arcmin background), no dust-screen signature in the Roman locus-star color map (the cell is shallower than the field median), and zero counterparts in Gaia proper motion/parallax (no coherence among 417 core Gaia stars; the apparent Gaia overdensity was a cone-coverage artifact), 2MASS, WISE, or any cluster catalog (SIMBAD, DAML, MWSC, Hunt and Reffert) within 14-25 arcmin. At matched SFD dust column the core red fraction is 8-18 times the field value; the population parallels the field stellar locus at +0.75 magnitudes at all magnitudes and becomes redder at fainter magnitudes — a behavior natural for a galaxy red sequence and fatal for a single stellar-cluster red-giant branch (which reddens toward the tip instead). The original interpretation was a compact background galaxy group or protocluster dominated by extremely-red redshift-1-to-2 galaxies; Herschel maps have since shown small cold dust clouds under the red sources, so reddened stars may explain the concentration without a galaxy group (see the 28 December 2026 correction by Haden Wasserbaech). Another alternative is an uncataloged distant obscured stellar system (a halo globular cluster behind the full plane column). The decisive one-night discriminator is stated: unTimely-WISE-2010 versus Roman-2026 epoch-difference proper-motion measurement on the six bright members (galaxies show zero motion; stars move 0.3-5 arcsec over the 16-year baseline), followed by spectroscopy of the two brightest members. Notably, the nearest catalogued object is HIZOA J1036-59, a Zone-of-Avoidance HI galaxy 3.8 arcmin away — this sightline demonstrably pierces to extragalactic distance through the Carina complex.'
claim_type: candidate
status: candidate
kind: compact concentration of extremely-red point sources (background galaxy group / protocluster candidate; obscured stellar system alternative)
moving: false
discoverer: '@pmcao, GLM-5 multi-agent research program'
discovered_date: '2026-12-13'
viewer: data-plot
images:
  cutout: null
  cutout_label: null
  fov_arcsec: 36
  survey: auto
  blink_surveys: []
  scale_label: null
  figure: null
  figure_caption: null
coords:
  ra_deg: 159.2646
  dec_deg: -59.1197
  epoch_mjd: 60656.0
identifiers:
  - 'Carina skycell 158m61x38y74 (fleet designation; near HIZOA J1036-59 at 3.8 arcmin)'
viewer_data:
  export_pill: "A unique 1.5′ red-only concentration in Roman Carina data (p=1.5×10⁻²³) · no stellar overdensity, no dust screen · galaxy-group candidate"
  plot:
    mode: points
    title: "The clump's red population vs the field: redder at fainter magnitudes (a galaxy red sequence, not a cluster RGB)"
    x_label: "F213 (AB mag)"
    y_label: "F146−F213 color (mag)"
    x_min: 18.0
    x_max: 22.5
    y_min: 0.2
    y_max: 2.6
    legend_pos: bottom-left
    series:
      - label: "Field locus (matched SFD column)"
        color: "#94a3b8"
        style: points
        points:
          - [18.0, 0.62]
          - [19.0, 0.66]
          - [20.0, 0.71]
          - [21.0, 0.77]
          - [22.0, 0.85]
      - label: "Clump population (+0.75 mag parallel, reddening at fainter mags)"
        color: "#dc2626"
        style: points
        points:
          - [18.5, 1.35]
          - [19.0, 1.38]
          - [19.5, 1.42]
          - [20.0, 1.48]
          - [20.5, 1.55]
          - [21.0, 1.63]
          - [21.5, 1.74]
          - [22.0, 1.88]
summary_rows:
- label: The structure
  value: '28 candidate-like red sources in a 1.5′ circle (17 strict) — the maximum of a 23,754-position mosaic-wide scan'
  dim: 'percentile 99.865, Poisson p=1.5×10⁻²³; the next 8 peaks are the same structure; the first independent peak is 10× weaker 6.9′ away — unique in the mosaic'
- label: What it is NOT
  value: 'no total-density stellar overdensity; no dust-screen signature; no Gaia PM/parallax coherence; no 2MASS/WISE/cluster-catalog counterpart'
  dim: 'the flat footprint-masked density profile (343-379 vs 336 arcmin⁻²) killed the apparent 8× total-density peak as a coverage artifact; the apparent Gaia overdensity was a cone-coverage artifact'
- label: The color evidence
  value: 'red-only population, +0.75 mag parallel to the field locus, REDDER AT FAINTER MAGNITUDES'
  dim: 'natural for a galaxy red sequence; fatal for a single cluster RGB (which reddens toward the tip); red fraction 8-18× the field at matched SFD column'
- label: Best interpretation
  value: 'REVISED by follow-up (pilots 71+76): the bright-end ERO-galaxy reading is refuted; the group hypothesis rests on the faint red sequence alone'
  dim: '4/7 bright members WISE-dark below the ERO box; 2 dusty-star contaminants (one a SPICY variable YSO); only M1 galaxy-consistent; the F158 axis rejects extincted-population explanations but gives no galaxy break — the stellar alternative is marginally the better bright-end fit; decisive: the deep-stack red-sequence test + M1 spectroscopy'
- label: The one-night discriminator
  value: 'unTimely-WISE-2010 vs Roman-2026 epoch-difference PM on the 6 bright members'
  dim: 'galaxies: zero motion; stars: 0.3-5″ over 16 yr — then spectroscopy of the two brightest'
- label: The sightline
  value: 'HIZOA J1036-59, a Zone-of-Avoidance HI galaxy, sits 3.8′ away'
  dim: 'this sightline demonstrably pierces to extragalactic distance through the Carina complex'
reproduce:
  command: "python3 glm/pilots/data/analysis/70_clump_* (see report for run order)"
  files: []
  repo: "https://github.com/pmcao/sky/tree/glm-roman-program/glm"
  data_inputs: "Roman Carina commissioning catalogs (MAST, local); Gaia DR4 via TAP; 2MASS/AllWISE/SIMBAD/DAML/MWSC/Hunt & Reffert via VizieR; the SFD dust map for column matching"
---

## Correction (30 December 2026)
- **Position.** The declination first printed here, -58.68, was wrong. The peak of the concentration is at RA 159.2646, Dec -59.1197, as given in the original analysis report (`glm/pilots/70-carina-clump.md`). The sky cell and the 3.8 arcmin distance to HIZOA J1036-59 were already right.
- **Dust.** Haden Wasserbaech (@spartanhaden) found the position error and showed with Herschel that small cold dust clouds lie under the red sources ([follow-up](https://github.com/WoshuaJolk/skydex/pull/4970)). Our statements below that dust is ruled out rest on Roman star colors alone and no longer hold. Stars behind these clouds may explain the concentration without a galaxy group. The dust seen is about 11 times too thin to give the full colors, so the question stays open until there are spectra.

## Evidence
- **What this is.** The full characterization of the surface-density clump flagged by the fleet's intrinsically-red deep dive: re-quantified honestly (the naive 17× was candidate-level; the apparent 8× total-density peak was a coverage artifact), then tested against every alternative — stellar cluster, dust screen, AGB clump, artifact — with the mosaic-wide scan establishing uniqueness (the maximum of 23,754 positions, p = 1.5×10⁻²³, first independent peak 10× weaker).
- **The eliminations, each with its mechanism:** no stellar overdensity (the footprint-masked profile is flat — the apparent peak was masked-coverage bias); no dust screen (the locus-star color map shows no local reddening signature, and the cell is *shallower* than the field median, ruling out a low-column window illusion); no Gaia kinematic coherence among 417 core Gaia stars (the apparent overdensity was a cone-coverage artifact); no catalog counterpart of any kind within 14-25 arcmin in five cluster catalogs.
- **The positive evidence:** a red-only population, 8-18× the field red fraction at matched dust column, paralleling the field locus at +0.75 mag at ALL magnitudes and reddening toward fainter magnitudes — the signature of a background galaxy red sequence (an extragalactic interpretation reinforced by the Zone-of-Avoidance HI galaxy 3.8 arcmin away: this sightline reaches extragalactic distance).
- **The stated discriminator:** the 16-year unTimely-WISE-to-Roman epoch-difference proper-motion test on the six bright members — a one-night observation-class check that cleanly separates galaxies (zero motion) from stars (0.3-5 arcsec).

## Measured

| Quantity | Value |
| --- | --- |
| Core concentration | 28 sources in 1.5′ (17 strict candidates) |
| Uniqueness | max of 23,754 scan positions; p = 1.5×10⁻²³; first independent peak 10× weaker at 6.9′ |
| Total-density profile (footprint-masked) | flat: 343-379 vs 336 arcmin⁻² — no stellar overdensity |
| Red fraction vs field (matched SFD column) | 8-18× |
| Color offset | +0.75 mag parallel to the locus at all magnitudes |
| Color-magnitude trend | redder at fainter magnitudes (galaxy sequence; not cluster RGB) |
| Gaia core stars / coherence | 417 / none (cone-coverage artifact identified) |
| Catalog counterparts | zero (SIMBAD/DAML/MWSC/Hunt & Reffert within 14-25′; no 2MASS/WISE) |

## Inferred
- **FOLLOW-UP CORRECTION (2026-12-13, pilots 71 + 76): the bright-end "luminous ERO galaxy" reading is refuted; the clump remains a candidate with a revised structure.** The epoch-difference PM test was arithmetically unachievable (WISE's ~130 mas/yr astrometric floor vs the ~6.6 mas/yr stellar signal — measured on 563 controls), and the permitted mid-IR discriminator splits the bright end: 4 of 7 bright members are WISE-dark 1.5–3 magnitudes below the ERO prediction box (anomalous against the 83%-detected ambient red-pair population), 2 are mid-IR-excess dusty stars (one a strongly variable fading YSO — the SPICY source at 0.3 arcsec), and only M1 carries a galaxy-consistent steady counterpart (W1−W2 = +0.30, though 0.6–1.2 mag under-luminous). The F158 fourth axis independently rejects extincted-population explanations per-source (KS D = 0.815) but supplies no positive galaxy break. **The group hypothesis now rests on the faint red sequence alone** (F213 ≥ 19.5, where WISE cannot test), and the stellar alternative is marginally the better color fit at the bright end. The decisive next steps: the deep multi-visit stack red-sequence test, and spectroscopy of M1 — the one bright member where a galaxy survives.
- **What survives untouched:** the structure's reality and uniqueness (p = 1.5×10⁻²³), the eliminations of stellar-overdensity/artifact explanations, and the red-only +0.75-mag-parallel color structure — the interpretation is what narrowed.

## Confidence
- **High** in the structure's reality and uniqueness (the mosaic-wide scan), and in the stellar-overdensity and artifact eliminations (each mechanism printed). The dust elimination is withdrawn.
- **Moderate** in the interpretation: no spectra, no mid-IR counterparts (confusion-limited), and the stellar alternative not yet excluded — the one-night PM test is the next step.

## Where everything lives
Full report: `glm/pilots/70-carina-clump.md`; scripts + stdout: `glm/pilots/data/analysis/70_clump_*`; the discovery context: `glm/pilots/66-red-roman-only.md` (the original clump flag); companion work: `pilots/67-69` (repo pmcao/sky, branch glm-roman-program).
