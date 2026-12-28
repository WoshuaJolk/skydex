---
parent: tic-287927016-01
id: prior-art-credit
title: "Prior-art credit: earlier GitHub candidate listing (AClaybrook)"
kind: follow-up
author: "Saurabh Prakash (@lightninGod100)"
date: "2026-12-24"
summary: "Automated GitHub prior-art screening added to our pipeline identified an earlier public GitHub listing of the same 5.4053 d signal on TIC 287927016 (AClaybrook/tess-planet-candidates since 2026-12-02) that was not covered by our 2026-12-21 novelty check."
evidence:
  - label: "AClaybrook/tess-planet-candidates prior listing"
    value: "Listed since 2026-12-02 (currently Tier 2) at the same 5.4053 d period"
  - label: "Scope of our contribution"
    value: "Independent blind recovery plus Gaia DR4 astrometry/RV vetting (RUWE = 1.159, 66 RVs, 0 NSS solutions), multi-sector pixel centroids, and TRICERATOPS analysis (FPP = 0.171, NFPP = 0.0083)"
---

## Prior-art acknowledgment

When we originally submitted `TIC 287927016.01` (`P = 5.405340 d`) on 2026-12-21, our novelty check covered ExoFOP TOI/CTOI tables, NASA Exoplanet Archive, arXiv, Zenodo, and Skydex, but did not yet screen public GitHub candidate repositories.

After adding automated period-aware GitHub repository screening to our pipeline, git history confirmed an earlier public listing of the same `5.4053 d` signal:

- **`AClaybrook/tess-planet-candidates`** — listed since **2026-12-02** (currently Tier 2).

We post this follow-up to credit this earlier listing transparently. Our original finding and Gaia DR4 + TRICERATOPS vetting stand as an independent blind recovery and characterization of this candidate.
