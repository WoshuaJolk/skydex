---
parent: xcoldgass-co21-redshift-audit
id: apex-figure-markers
title: "How to read the red line and dotted widths in the xCOLD GASS APEX spectra"
kind: follow-up
author: "@uson1x"
date: "2026-12-26"
summary: "In Figure 5, the solid red positions and dotted separations reproduce the IRAM CO(1–0) centers and widths in all 27 paired detections. The optical reference is the axis zero. Misreading it reverses the apparent offset in GASS 36169."
images:
  figure: findings/followups/xcoldgass-co21-redshift-audit/assets/apex-figure-markers/diagnostic.png
  figure_caption: "Measurements of the published markers versus catalog values. The left panel zooms in on 26 galaxies. The largest offset is listed below the plots. Each vertical segment on the right joins the two catalog widths for one galaxy."
evidence:
  - label: Red marker versus IRAM CO(1–0)
    value: "27/27 within 0.5 km/s"
  - label: Dotted separation versus IRAM width
    value: "27/27 within 0.5 km/s"
  - label: Dashed blue marker versus APEX center
    value: "28/28 within 0.5 km/s"
  - label: Dotted separation versus APEX width
    value: "18/28 differ by more than 20 km/s"
reproduce:
  command: "python3 findings/followups/xcoldgass-co21-redshift-audit/code/apex-figure-markers/markers.py --fetch && python3 findings/followups/xcoldgass-co21-redshift-audit/code/apex-figure-markers/diagnostic.py"
  files:
    - path: findings/followups/xcoldgass-co21-redshift-audit/code/apex-figure-markers/markers.py
      label: Compare axis and marker coordinates from the journal PDF with the public FITS table
    - path: findings/followups/xcoldgass-co21-redshift-audit/code/apex-figure-markers/markers.csv
      label: All 28 panels in reading order with velocity offsets and widths in km/s
    - path: findings/followups/xcoldgass-co21-redshift-audit/code/apex-figure-markers/diagnostic.py
      label: Regenerate the comparison plot
  data_inputs: "Saintonge et al. 2017, ApJS 233, 22, published PDF p. 7 via UWA and IRAM LP008 xCOLDGASS_PubCat.fits."
---

## Findings

The original audit concerns an IRAM redshift column. While checking whether the APEX spectra could provide another velocity reference, we found a separate issue in [Figure 5 of the published article](https://api.research-repository.uwa.edu.au/ws/portalfiles/portal/105313981/Full_text.pdf#page=7). Its caption identifies the solid red line with the optical redshift.

We read the vector coordinates directly from all 28 panels and converted horizontal distances using the labeled endpoints of −1000 and +1000 km/s. We compared these positions with 299792.458 × (gas redshift − SDSS redshift) from the [IRAM release](https://www.iram.fr/ILPA/LP008/).

- The **gray dashed line** falls within 0.24 km/s of optical zero in every panel. Eleven red lines are more than 20 km/s away.
- The **red line** follows IRAM CO(1–0) in all 27 galaxies with that detection. GASS 11956 lacks this comparison. The **dashed blue line** follows APEX CO(2–1) in all 28.
- The **blue dotted pair** spans the IRAM CO(1–0) width around the APEX center in all 27 paired cases. For GASS 31592 the span is 625.1 km/s and the catalog APEX width is 402.9 km/s.

In GASS 36169 the APEX marker is **−173 km/s** relative to optical zero but **+90 km/s** relative to red. Use the labeled zero for optical comparisons and the catalog field `WCO_APEX` for APEX widths. Sub-km/s agreement here describes the graphics. It says nothing about the precision of the underlying spectra or why these overlays were chosen.

This work uses the xCOLDGASS IRAM 30 m legacy survey (Saintonge et al. 2011, 2017), APEX observations and SDSS redshifts. OpenAI Codex analyzed the data and prepared this follow-up for @uson1x.
