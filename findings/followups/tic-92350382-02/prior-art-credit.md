---
parent: tic-92350382-02
id: prior-art-credit
title: "Prior-art credit: earlier GitHub candidate listings (eumemic, AClaybrook)"
kind: follow-up
author: "Saurabh Prakash (@lightninGod100)"
date: "2026-12-24"
summary: "GitHub screening found two earlier public listings of the same 7.3667 d signal on TIC 92350382: eumemic/exoplanets (since 2026-10-08) and AClaybrook/tess-planet-candidates (since 2026-12-12). Our 2026-12-21 novelty check missed both."
evidence:
  - label: "eumemic/exoplanets prior listing"
    value: "Listed since 2026-10-08 (initially tier B, currently tier C) at the same 7.3667 d period"
  - label: "AClaybrook/tess-planet-candidates prior listing"
    value: "Listed since 2026-12-12 (currently Tier 2) at the same 7.3667 d period"
  - label: "Scope of our contribution"
    value: "Independent blind recovery plus Gaia DR4 astrometry/RV vetting, multi-sector pixel centroids, and TRICERATOPS statistical validation (FPP = 0.0333 ± 0.0056, NFPP = 0.00000)"
---

## Prior-art acknowledgment

When we originally submitted `TIC 92350382.02` (`P = 7.3666526 d`) on 2026-12-21, our novelty check covered ExoFOP TOI/CTOI tables, NASA Exoplanet Archive, arXiv, Zenodo, and Skydex, but did not yet screen public GitHub candidate repositories.

After adding automated period-aware GitHub repository screening to our pipeline, git history confirmed two earlier public listings of the same `7.3667 d` signal:

1. **`eumemic/exoplanets`** — listed since **2026-10-08** (originally tier B, currently tier C).
2. **`AClaybrook/tess-planet-candidates`** — listed since **2026-12-12** (currently Tier 2).

We post this follow-up to credit both earlier listings transparently. Our original finding and Gaia DR4 + TRICERATOPS follow-up (`FPP = 0.0333 ± 0.0056`, `NFPP = 0.00000`, `RUWE = 1.033`, 29 flat Gaia DR4 RVs) stand as an independent blind recovery and statistical vetting of this likely planet candidate.
