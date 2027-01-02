---
id: lensed-sn-pairs-rxcj2211-macsj0553-hendrik
name: One probable and one possible lensed supernova pair (RXC J2211, MACS J0553)
batch_count: 2
short_description: Two distant galaxies, each doubled by a galaxy cluster, each with a fading red point in both images
claim: 'Candidates: two pairs of faded red point sources in public JWST NIRCam images of galaxy clusters, probably (RXC J2211) and possibly (MACS J0553) one supernova seen twice through gravitational lensing. In RXC J2211.7-0350 the two points are already reported to TNS as AT 2024aihk and AT 2024aihj; only the proposed link between them is new. In MACS J0553.4-3342 we found no earlier report of the two points. No spectra; types and redshifts are not confirmed.'
claim_type: new discovery
status: candidate
kind: lensed-supernova-candidates
moving: false
discoverer: Hendrik (@Ginandstocks)
discovered_date: '2026-12-29'
viewer: data-plot
images:
  cutout: findings/assets/lensed-sn-pairs-rxcj2211-macsj0553-hendrik/macsj0553_before_after.webp
  cutouts:
  - src: findings/assets/lensed-sn-pairs-rxcj2211-macsj0553-hendrik/macsj0553_before_after.webp
    label: MACS J0553 · 2024-10-31, 2025-12-29 and difference
  - src: findings/assets/lensed-sn-pairs-rxcj2211-macsj0553-hendrik/rxcj2211_before_after.webp
    label: RXC J2211 · 2024-11-18, October 2025 and difference
  - src: findings/assets/lensed-sn-pairs-rxcj2211-macsj0553-hendrik/macsj0553_colour.webp
    label: MACS J0553 · colour, 8 arcsec
  - src: findings/assets/lensed-sn-pairs-rxcj2211-macsj0553-hendrik/rxcj2211_colour.webp
    label: RXC J2211 · colour, 18 x 7 arcsec
  - src: findings/assets/lensed-sn-pairs-rxcj2211-macsj0553-hendrik/macsj0553_field.webp
    label: MACS J0553 · 60 arcsec field
  - src: findings/assets/lensed-sn-pairs-rxcj2211-macsj0553-hendrik/rxcj2211_field.webp
    label: RXC J2211 · 60 arcsec field
  cutout_label: JWST NIRCam, North up, East left
  fov_arcsec: 8
  survey: auto
  blink_surveys: []
coords:
  ra_deg: 88.369421
  dec_deg: -33.70504
  epoch_mjd: 60614.0
identifiers:
- MACS J0553.4-3342 image A (88.369421 -33.705040)
- MACS J0553.4-3342 image B (88.369265 -33.704526)
- AT 2024aihj (332.945716 -3.842641)
- AT 2024aihk (332.942684 -3.843346)
summary_rows:
- label: MACS J0553, image A
  value: 88.369421 -33.705040
  dim: F322W2 397 nJy, F150W2 89 nJy on 2024-10-31 (difference) · gone 2025-12-29
- label: MACS J0553, image B
  value: 88.369265 -33.704526
  dim: F322W2 118 nJy, F150W2 35 nJy · 1.9 arcsec from A, same lensed arc
- label: RXC J2211, image 1
  value: AT 2024aihj · 332.945716 -3.842641
  dim: F322W2 135 -> F277W 21 nJy in 11 months · known point
- label: RXC J2211, image 2
  value: AT 2024aihk · 332.942684 -3.843346
  dim: F322W2 145 -> F277W 24 nJy in 11 months · known point
- label: what is new
  value: the link (RXC J2211); points and link (MACS J0553)
  dim: as far as our checks reach
- label: not settled
  value: no spectra
  dim: 'MACS J0553: one lens model disagrees, brightness ratio unexplained'
viewer_data:
  export_pill: RXC J2211 · both images, long-wave filters
  plot:
    mode: timeseries
    x_label: Days since 2024-11-18
    y_label: Flux (nJy, PSF fit)
    y_min: -20
    y_max: 165
    legend_pos: top-right
    series:
    - label: Image 1 (AT 2024aihj), 2.4-5 µm filters
      color: '#d97706'
      style: points
      points:
      - - 332.3
        - 21.2
        - 3.0
      - - 0.0
        - 135.0
        - 3.1
      - - 332.3
        - 22.3
        - 4.3
      - - 332.3
        - 24.1
        - 3.3
      - - 717.1
        - 5.1
        - 5.3
    - label: Image 2 (AT 2024aihk), 2.4-5 µm filters
      color: '#2563eb'
      style: points
      points:
      - - 332.3
        - 24.0
        - 2.1
      - - 0.0
        - 144.7
        - 3.0
      - - 332.3
        - 17.7
        - 3.0
      - - 332.3
        - 21.4
        - 3.4
      - - 717.1
        - -7.2
        - 4.9
reproduce:
  command: python3 findings/code/lensed-sn-pairs-rxcj2211-macsj0553-hendrik/measure.py
  files:
  - path: findings/code/lensed-sn-pairs-rxcj2211-macsj0553-hendrik/measure.py
    label: Re-measures all four points in the public JWST mosaics (aperture photometry)
  - path: findings/code/lensed-sn-pairs-rxcj2211-macsj0553-hendrik/measurements.csv
    label: All PSF, difference and Hubble measurements used here
  repo: null
  data_inputs: Public JWST NIRCam level-3 mosaics, programmes 5594, 6882 and 10005, from stpubdata.s3.amazonaws.com
credit:
  observed_by: NASA/ESA/CSA James Webb Space Telescope, programmes 5594, 6882 (VENUS) and 10005; NASA/ESA Hubble Space Telescope. AT 2024aihk and AT 2024aihj were reported to TNS by JCAST (2025TNSTR4445).
  measured_by: Hendrik (@Ginandstocks) with Claude (Anthropic)
  found_by: Hendrik (@Ginandstocks) with Claude (Anthropic)
data:
  survey: JWST NIRCam
  release: Public MAST archive, as of 2026-12-29
  usage_rules: Public NASA archive data; no proprietary period.
known_check:
  date: '2026-12-29'
  sources:
  - 'TNS: local copy of the public list dated 2026-12-27'
  - NED cone search
  - Skydex main and pull requests by position
  - arXiv, OpenAlex and web search
  - VENUS lensing census, arXiv:2611.33142 and arXiv:2512.05180
  result: 'RXC J2211: both points are in TNS (AT 2024aihk, AT 2024aihj; reported 2025-11-05, no type, no redshift). We found no statement that they belong together. MACS J0553: no TNS object within 300 arcsec in the copy, no hit elsewhere. The arcs themselves are published. The observing teams may know either case. SIMBAD could not be checked.'
reported_to: not yet
---

## Evidence
**MACS J0553.4-3342 (points not found in any earlier report)**
- Two red point sources lie 1.9 arcsec apart in one lensed arc (system 14 in the SLICE table, arXiv:2503.17498). Both were bright on 2024-10-31 and gone on 2025-12-29.
- They are the only point sources in the difference image of the surrounding 8 x 8 arcsec (71 and 22 sigma in F322W2).
- Their colours are similar: F150W2/F322W2 = 0.22 (A) and 0.29 (B).
- The two end knots of the arc have equal brightness in three Hubble filters (103/166/161 and 110/175/174 nJy in F435W/F606W/F814W, errors 8-17 nJy). The end knots match in color, but the southern half of the arc has two to six times the surface brightness of the northern half, so the arc is not a simple mirrored pair.
- The glafic v2 lens model puts both points at nearly the same place in the source galaxy (0.23 arcsec apart for z = 2, 0.11 for z = 3).

**RXC J2211.7-0350 (points known, link proposed here)**
- AT 2024aihj and AT 2024aihk lie on two thin arcs that arXiv:2512.05180 (table S2, system 24, z = 3.2 ± 0.2, photometric) lists as two images of one galaxy.
- The arcs are mirrored. Each point sits at the inner end of its arc, about 0.2 arcsec to the same side.
- The arcs have the same colours in twelve filters (constant ratio 0.69, chi2 15.5 for 11 degrees of freedom).
- Both points faded roughly sevenfold between November 2024 and October 2025, had similar colours then, and are undetected on 2026-11-05.

**Checks for both**
- Each point appears in all 6-9 individual exposures per filter of the bright epoch.
- Hubble shows no earlier point: RXC J2211 in F105W and F160W (2015, noise about 20 nJy); MACS J0553 in F814W (2012), F105W (2016, 2023) and F160W (twice in 2016), where only constant arc light is seen. These include the RELICS-era images.

## Measured
| Point | 2024 F150W2 | 2024 F322W2 | Later |
|---|---|---|---|
| MACS J0553 A | 89.3 | 397.2 | gone 2025-12-29 |
| MACS J0553 B | 34.8 | 118.0 | gone 2025-12-29 |
| AT 2024aihj | 34.8 ± 1.9 | 135.0 ± 3.1 | F277W 21.2 ± 3.0, F444W 24.1 ± 3.3 (2025-10-16); F444W 5.1 ± 5.3 (2026-11-05) |
| AT 2024aihk | 74.1 ± 1.7 | 144.7 ± 3.0 | F277W 24.0 ± 2.1, F444W 21.4 ± 3.4 (2025-10-16); F444W −7.2 ± 4.9 (2026-11-05) |

Fluxes in nJy. MACS J0553 values are difference fluxes (2024 minus 2025). RXC J2211 values are PSF fits to single exposures. The PSF fits listed for MACS J0553 in `measurements.csv` still contain arc light, also in 2025.

## Inferred
- **RXC J2211:** one Type Ia template fits both images about as well as two unrelated ones (chi2 45.5 against 44.1, 34 points, 10 % model error), with image 1 leading by about 195-225 days. A Type Ibc template also works (46.1, delay 105-135 days), but two separate ones fit better (38.3). IIP templates fit poorly. The type is not determined. With the model magnification of 11.5 for image 2, the peak would be M_B = −18.9 (Ia, dust corrected) or −17.2 (Ibc), both normal.
- **MACS J0553:** one supernova fits with several types and a delay between about −110 and +80 days, zero included. With two colours this is a weak test.
- **Further images (rough model estimates):** RXC J2211 near 332.925 −3.834, some 60-75 years ago. MACS J0553 near 88.366 −33.718, some 15-35 years ago.

## Confidence
Judgment calls, not computed probabilities.
- All four points are real and faded: high.
- RXC J2211 is one supernova seen twice: probable.
- MACS J0553 is one supernova seen twice: possible, **not settled**.

## Arguments against
**MACS J0553**
- The older lenstool v1 model puts the points 0.7-0.9 arcsec apart in the source plane and gives no image pair there. It contradicts glafic.
- Image A is brighter than B by 2.6 (F150W2) and 3.4 (F322W2). A simple pair at a critical line should be about equal, and the ratio should not depend on colour. A time delay or residual arc light could cause this; we have not shown it.
- A bright, red knot 0.3 arcsec from A is probably a cluster galaxy on the arc. It could distort the local lensing, which might explain both points above. This is a guess.
- A lies almost midway between the end knots, B does not. Simple mirroring does not fit exactly.
- The arc redshift is only roughly known: photometrically about 2 to 3.2; 3.25 from a published lens model.
- Two microlensed stars would each need a magnification of about 10,000-30,000 at the same time. Unlikely, not excluded.

**RXC J2211**
- The source-plane separation is 0.75-0.93 arcsec, not zero. It is as large as the quoted scatter of lens models for this cluster (0.85 arcsec).
- The model predicts a clearly higher magnification for image 1 than for image 2, yet they are almost equally bright.
- Only one lens model could be used.

**Both**
- No spectrum of any point or arc.
- Two unrelated supernovae in one galaxy are not strictly excluded.
- Over about 25 point-like transients in 21 cluster fields, the chance of any random pair within 2 arcsec is about 1 % (rough estimate, no simulation; arc membership and colour not counted).

## Left out
- Three new points in Abell 402 looked like a triple image, but lie in three different galaxies.
- A pair in PLCK G287 was rejected by the lens models.

## Open questions
- Spectra of the arcs would fix the redshifts. Public NIRSpec slits of programme 10005 miss both RXC J2211 points (nearest 4.6 arcsec).
- Newer lens models for both clusters would test the pairing.
- SIMBAD was not reachable on 2026-12-29 and has not been checked. TNS was checked in a copy from 27 December.

## Reproduce
`measure.py` needs numpy and astropy, reads small pieces of the public mosaics and takes about a minute. It uses a 0.10 arcsec aperture with a local ring. On the arcs the ring contains galaxy light, so its values differ from the PSF fits (for example AT 2024aihj F322W2: 111.5 against 135.0 nJy).

## Corrections
- **2026-12-30:** MACS J0553 is downgraded from probable to possible. An independent check finds that the southern half of the arc has two to six times the surface brightness of the northern half, and that nothing stands at the mirror position of image B (at most 6 nJy where 69 nJy are expected). The follow-up of Owen Colegrove found the missing image first. One supernova seen twice still works if the red galaxy between A and B acts as a lens itself. That has not been modeled. Both points remain real.
- **2026-12-30:** RXC J2211 is strengthened. Both arcs have the same surface brightness, and both points sit at the same end in mirror image, as expected for two images of one galaxy. The only lens model places the points 0.75 to 0.93 arcsec apart in the source, which speaks against it. A spectrum is still missing.
