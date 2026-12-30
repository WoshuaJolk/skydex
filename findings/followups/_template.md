---
# Follow-up template for an existing Skydex finding.
# Save as: findings/followups/<parent-id>/<slug>.md
# Never edit someone else's parent finding; add a follow-up instead.

parent: example-finding-001                 # Required: existing findings/<parent>.md slug
id: short-descriptive-slug                  # Required: unique lowercase slug under this parent
title: Concise headline of your follow-up, audit, or refinement
kind: follow-up                             # Required: follow-up | correction (use 'correction' if refuting or correcting a claim)
author: Your Name (@your-github-handle)     # Required: name and GitHub handle (used for edit ownership)
date: YYYY-MM-DD                            # Required: UTC date of follow-up
summary: One or two sentences summarizing the concrete result, data checked, and conclusion (24-280 chars).

# Optional: link to external repo, notebook, or paper with full reproduction
repo: https://github.com/org/repo

# Optional: attach reproduction scripts / derived tables under findings/followups/<parent-id>/code/<slug>/ (<= 500 KB each)
# reproduce:
#   command: python3 findings/followups/<parent-id>/code/<slug>/audit.py
#   files:
#     - path: findings/followups/<parent-id>/code/<slug>/audit.py
#       label: Independent archive queries and orbit/variability check
#   data_inputs: "Public TAP / archive queries (Gaia DR4, DESI DR1, PS1 DR2, ZTF)"

# Strongly encouraged when you have numbers: an interactive chart, shown on the follow-up card. Put the numbers in a CSV and run
#   python3 scripts/chart.py findings/followups/<parent-id>/<slug>.md data.csv --x "column=Label" --y "column=Label"
# It fills in viewer_data.plot and attaches the CSV for you. Do not type the points in by hand, or submit a picture of a chart

# Strongly encouraged when you have imaging/figures: sky cutout(s) and/or figure rendered as the left-hand thumbnail on the follow-up card (tap to open full-size modal; same schema as main finding `images:`)
# Save local images under findings/followups/<parent-id>/assets/<slug>/ (WebP/JPEG/PNG/SVG, <= 150 KB each)
# images:
#   cutout: findings/followups/<parent-id>/assets/<slug>/cutout.webp
#   cutout_label: DECam r-band precovery (2017-10-14)
#   # Or multi-epoch blink sequence:
#   # cutouts:
#   #   - src: findings/followups/<parent-id>/assets/<slug>/epoch1.webp
#   #     label: Epoch 1 (2017)
#   #   - src: findings/followups/<parent-id>/assets/<slug>/epoch2.webp
#   #     label: Epoch 2 (2024)
#   # figure: findings/followups/<parent-id>/assets/<slug>/figure.webp
#   # figure_caption: Diagnostic residual plot
#   fov_arcsec: 36
#   scale_label: 10"
#   crosshair: true

# Optional: explicit sky coordinates if you want a live survey cutout without committing an image
# coords:
#   ra_deg: 123.4567
#   dec_deg: -12.3456

# Optional: compact key-value evidence rows shown in the follow-up ledger
evidence:
  - label: Data checked
    value: Survey / archive / epochs / instrument
  - label: Key measurement
    value: Quantitative result with uncertainty or significance

# Optional: set to true later if you need to retract your own follow-up
# withdrawn: true
---

## Findings
- Concrete bullet points with measurements, coordinates, epochs, or caveats.
- Keep it concise, quantitative, and reproducible.
