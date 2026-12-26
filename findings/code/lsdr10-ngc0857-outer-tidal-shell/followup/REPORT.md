# NGC 0857 independent DSS2 and catalogue audit
2026-12-26 · Dated follow-up to the original finding.

The published candidate [Skydex](https://skydex.org/lsdr10-ngc0857-outer-tidal-shell) (merged PR #4007, https://github.com/macrogrants/skydex/pull/4007) is a southeastern arc ~152″ from the host, originally deferred as a possibly unrelated diffuse galaxy. The cutoff is claimed near 168″. Independent audit centre RA 33.15396537650555°, Dec −31.944630212617°; feature-centred searches RA 33.1990°, Dec −31.9626°.

## Independent telescope plate
Actual public STScI DSS FITS retrieval (see retrieval.tsv), AAO-SES red UK Schmidt plate A2XE / OR17812, header 1997-11-22T12:55:00; 494×493 scanner image; WCS pixel size ~1.009″. This is not DECam data. Native WCS, no host subtraction, robust sky plane on 190–235″ annulus, compact mask using 5× high-pass scatter, uniform 15″ and 30″ known-star masks. No claim of calibrated surface brightness or a global statistical significance on a photographic scanner image.

| Quantity | 15″ mask | 30″ mask |
|---|---:|---:|
| SE rim mean / disjoint blank-aperture scatter | 6.22 | 7.18 |
| SE full wedge mean / disjoint blank-aperture scatter | 6.80 | 7.10 |
| NW rim same mean/scatter | 0.42 | 0.45 |
| SE 125–142″ median residual scanner units | 169.10 | 172.17 |
| SE 150–160″ median | 230.32 | 233.82 |
| SE 168–180″ median | 68.96 | 84.57 |

For the full wedge, equal-geometric-area disjoint circles require 19 controls on radius 205″ (full wedge ~33″ effective radius), not 24 overlapping circles. Rim supports 24 circles spaced by ~53.52″ (effective radius 23.81″ or 23.00″). With 30″ mask 22 rim apertures survive coverage cuts. Broad rim mean/blank scatter above is descriptive, not sigma. Independent plate peak in the 3″ radial bins around 161″, not an exact match to DECam 154.5″; outer decrease clearly persists. The radial profile also has a bright inner peak ~131″, and limited resolution/sky and plate response mean the arc's precise physical shape remains uncertain.

## Feature-centred catalogue checks
Host-centred 120″ search cannot reach candidate centre (~152″). Queried 120″ directly around the feature in VizieR Harvard TSV, returned valid table headers but no entries: DES Y3 LSBGs J/ApJS/252/18 (both tables), SMUDGes II J/ApJS/257/60, III J/ApJS/261/11, IV J/ApJS/267/27, APM J/MNRAS/278/1025/galaxy, 2MASS XSC VII/233/xsc, Arp-Madore VII/170/catalog, ESO/Uppsala VII/34C/catalog and RC3 VII/155/rc3. Catalogue sky coverage/selection may vary; this is not exhaustive novelty proof. Host positive control 2MRS J/ApJS/199/26/table3 returned 2MASX J02123698-3156404 at 0.25″, cz=3441±45 km/s (z~0.01148, separate measurement from quoted earlier 0.011695), type 0. Not a new host.

## Interpretation
Independent optical telescope/epoch check substantially strengthens reality of a diffuse feature and argues against DECam-only imaging artifacts. No host subtraction was needed to see the outward profile. It does not uniquely establish a bound/receding shell over disrupted/overlapping LSB galaxy or prove redshift association. One symmetric Sérsic model's poor fit is not exhaustive odds against the alternative. Spectroscopy or independently deeper imaging and specialist review would be valuable. Source plate, raw catalogue responses, code, output and source URLs/hashes included. AI-assisted analysis.
