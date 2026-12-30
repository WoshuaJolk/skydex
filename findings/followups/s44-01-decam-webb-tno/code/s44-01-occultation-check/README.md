# Testing S44-01 occultation forecasts

This directory includes the offline replay and its input tables. For the full reconstruction and any additional files named below, use the [complete code and data at the archived commit](https://github.com/VictorLiwentao/skydex/tree/19e7295f4bae79dbba008aa69d83357feee51514/findings/followups/s44-01-decam-webb-tno/code/s44-01-occultation-check/). Run reconstruction commands in that directory.

This follow-up to [the S44-01 report](https://skydex.org/s44-01-decam-webb-tno) uses the existing 40 DECam measurements from 30 observing dates and four Webb measurements from a single date. The original measurements were reported by Wentao Li, Samir Mohammad and Mithil Salunkhe. The Webb animation is the parent report's public 1.6 arcsecond NIRCam sequence. No new astrometry is added. Data sources include NOIRLab, NASA/ESA/CSA JWST via MAST, Gaia DR3 via CDS VizieR and JPL DE440s.

## Scope

An occultation can occur when a small body passes in front of a star for an observer on Earth. The search screened 81 cone queries around the 2027 and 2028 path for stars brighter than Gaia G 15.5. The queries returned 21,299 distinct sources with position, proper motion and parallax. Of 44 encounters passing the RUWE below 1.4, elongation at least 45 degrees and miss below one Earth radius plus two formal transverse errors cuts, 22 intersect the Earth ellipsoid in the nominal geocentric calculation. At 13 intersections the star is above 20 degrees and the Sun below −12 degrees at the point computed at geocentric closest approach. This includes oceans and remote sites. Predictions are conditional on this initial selection. Each alternative fit is evaluated near the same encounters. The comparison does not search for every event an alternative orbit might produce.

The joint model is the original DECam and Webb orbit. The ground solution omits Webb altogether. The inflated-error solution adds 100 mas to the reported DECam errors and 40 mas to the Webb errors in quadrature. The 30 ground omission runs retain Webb. An Earth intersection is a geometric screen for a point shadow axis. It ignores object size, stellar diameter, weather and local accessibility. Solar System light time is included. The stellar model uses linear proper motion and annual parallax, without radial motion, unresolved multiplicity or nonlinear photocenter changes. The first-order geocentric screen is insufficient to schedule a station.

## Observation planning

The initial uncertainty comes from linear propagation of each orbit covariance. For general visibility, windows.py samples five stations on a half-hour grid. The two-site test uses only candidate windows at W84 (CTIO) and T09 (Subaru), including both sites and at least two days between consecutive observations. best.csv uses W84 alone and at least seven days between a pair. multisite.csv lists the best candidate schedule for each combination of noise and assumed correlation. The first-event three-visit schedule is a hypothetical choice among the supplied windows, without telescope availability or source detectability guarantees.

Forecast the change in orbital variance by conditioning on the sky-position Jacobian at each date in coordinates whitened by the orbit covariance. In those units the starting covariance is the identity. The reduced covariance is I − Aᵀ(AAᵀ + E)⁻¹A where A is the linearized two-coordinate design and E is the error covariance. Correlation 0.5 means equally correlated same-coordinate errors between dates, even across sites. All numbers are conditional orbital uncertainties. Additional data may move the nominal prediction.

The diagonal stellar error estimate in ranking.csv is a two-axis scale without correlations. The separate projection.csv uses the full five-parameter Gaia covariance along and across the track for the four sources with a complete returned solution in our check. The first star has RUWE 0.993 and 11% multi-peak image windows. Its formal 18 km transverse contribution does not account for an unresolved companion or blend. Independent field imaging and an updated orbit are necessary before planning travel.

## Reproduction

Run replay.py with NumPy and pandas for the offline checks. Run figures.py with matplotlib and Pillow from a working copy to regenerate the chart. The Webb animation is available verbatim at https://raw.githubusercontent.com/macrogrants/skydex/main/findings/assets/s44-01-decam-webb-tno/webb1.6.webp.

For a full reconstruction, work in a fresh copy of this directory. Install Python 3.12, numpy, pandas, scipy, astropy, pyerfa, jplephem and requests. Supply [de440s.bsp](https://ssd.jpl.nasa.gov/ftp/eph/planets/bsp/de440s.bsp) in the working directory, SHA-256 c1c7feeab882263fc493a9d5a5b2ddd71b54826cdf65d8d17a76126b260a49f2.

    g++ -O3 -std=c++17 -fPIC -shared engine.cpp -o engine.so
    python setup.py
    python geom44.py
    python compare44.py
    python correct.py
    python forecast.py
    python compare.py

The supplied state is checked against a refit. For fresh cone queries, run gaia_cfa.py then screen.py after setup.py and before geom44.py. Use windows.py S44-01 to repeat the visibility screen. The original cone query receipts are in cfa.jsonl. covgaia.py provides optional live covariance lookups. VizieR availability varies. gaia.jsonl and correlations.csv preserve the four successful responses used in this version. Site visibility and Gaia calculations can change with updated Earth orientation and catalog records. The diagram uses a spherical one-radius guide for reference, while the intersection test uses an oblate ellipsoid.
