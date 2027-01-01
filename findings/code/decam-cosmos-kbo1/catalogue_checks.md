# Identification checks for CKB1301

The public data checked by **12 December 2026** yielded no compatible counterpart for CKB1301. Coverage is limited by catalogue dates, orbital uncertainties, approximate propagation and unpublished observations. Identification and discovery credit remain open.

## MPC Distant and Unusual

The table gives the nearest geocentric separations after approximate two-body propagation of **9,554 Distant** (SHA-256 `67eeaddff8a1b2cf005b5b119eb3f81d95c2a1330174f93359aca30956456c55`) and **43,411 Unusual** (SHA-256 `199b8a42069f34571b33eeba6f5d60aebd72c2e50d7ab9089c6b4077e33b17a3`) objects at five representative epochs across all five oppositions. We used the 33-position fit with the remeasured VST centroid and the same geocentric viewpoint for all five epochs. No object falls within 10′ at any of them. For each catalogue object, we also took the largest separation across the five dates. The smallest such value was 170.5′ for Distant and 1,170.6′ for Unusual.

| Reference epoch (UTC) | Observatory code | Distant closest | Unusual closest |
|---|---|---:|---:|
| 2013-02-12T03:24:04.750Z | W84 | 60.77′ | 34.92′ |
| 2014-03-01T03:14:47.188Z | W84 | 35.61′ | 66.65′ |
| 2015-02-23T08:35:14.086Z | 568 | 13.57′ | 11.80′ |
| 2019-02-15T06:46:08.728Z | X11 | 30.34′ | 26.17′ |
| 2020-01-22T11:02:38.359Z | T09 | 54.96′ | 24.51′ |

## MPC Isolated Tracklet File (ITF)

The 11 December 2026 MPC Isolated Tracklet File (`8,960,910` lines, SHA-256 `e7ec6b356dbb367d2928780950c0451283aa9c7c6a3f332620103f6bd3e5a3e2`) was re-screened on 12 December against the updated five-opposition orbit across 2013–2026 (7,226,714 rows in the date selection, then 6,909 in the spatial selection). We screened optical records at RA 09h–12h within 1.5° per coordinate of the daily prediction and interpolated six-hour geocentric samples to each epoch. **Zero screened observations lay within 60″**. The nearest was **152.5″** away. This screen cannot exclude unpublished observations or tracklets outside the screened cuts.

## Public Rubin Observatory (X05) MPC export

On 12 December 2026 we screened **8,406,977** observations from the [Asteroid Institute public Rubin X05 MPC export](https://b612.ai/rubin-mpc-downloads/) (covering 24 November 2024 to 14 July 2026, not necessarily continuously). Retaining 6,209 records in a broad surrounding sky strip and computing topocentric predictions at each observation time returned **0 reported detections within 5″**. On the three closest nights, grouping detections by UTC second identified [five candidate visits](rubin_april2026_visits.csv) where CKB1301’s predicted position lies inside the convex hull of other reported asteroids. The two nearest reports are of 2015 GZ80 on 14 April 2026 at 32.1″ and 20.5″. We did not inspect the visit images. Detector coverage, chip gaps and sensitivity remain unverified.

The [input export](https://storage.googleapis.com/asteroid-institute-public/production/rubin/mpc/obs_sbn/full/parquet/obs_sbn_X05_full.parquet) had ETag `e18a00c520815d64f5f2dce7d46a2cf8` on 12 December. The export can change.

## SkyDex duplicate check

The offline site checker flagged ten entries near the 2013 COSMOS coordinates. At the listed epochs, about 3,615–5,047 days later, each representative position was more than 20° from CKB1301. This proximity test alone misses individual members of batches.

We compared our orbit with the [public repository snapshot](https://github.com/macrogrants/skydex/tree/83eda69d509813cd846199098f2e2ef88fea71ea/findings) on 12 December 2026. A separate position scan used time-tagged data or representative coordinates from 81 of 87 moving or Solar System viewer entries. It included all 173 ADES PSV files under `findings/`. All 29 measurements in our own public entry were within 0.83″ of the revised track. The nearest other position tested was 2.55° away.

| Batch | Coordinates checked | Closest separation |
|---|---|---:|
| [Eleven DECam candidates](https://skydex.org/decam-archive-tnos-mpc-2026-11-15) | 160 positions for all 11 candidates | 19.65° |
| [GCT catalogue](https://github.com/macrogrants/skydex/blob/83eda69d509813cd846199098f2e2ef88fea71ea/findings/code/gct-archive-407-tnos/catalog.csv) | 158 entries in batch files plus 14 through separate entries and aliases | 6.92° |

We also compared **all 424 GCT orbits**, including the 252 without time-tagged positions in our check. The [GCT notes](https://skydex.org/gct-archive-407-tnos) explain the missing epochs and orbital phases. For each rounded barycentric ellipse we searched all phases independently at five times across the first and last UTC observation dates. We projected the ellipse from Earth, retained the smallest angular gap on each date and ranked by the larger of the two gaps. The closest of the 252 was GCT0376, with gaps of 0.66° and 0.46°. The same geometric comparison ranked the correct GCT counterpart first for all three documented overlaps with the DECam batch (PBFE27, PBFE61 and PBFP08).

This is a screening test. Rounded orbital elements and missing astrometry preclude a definitive exclusion. The check cannot establish official discovery priority or exclude private submissions.

## Earlier searches

The [original DECam log](https://github.com/macrogrants/skydex/blob/0e9c01cccb31d515916e52d12ef4ce767df9b4af/findings/code/decam-cosmos-kbo1/catalogue_checks.md) preserves the initial MPChecker, JPL, Gaia, comet and positive-control searches. Earlier SkyBoT queries used 5′ cones with `-filter=0`. The archived responses list one main-belt object near the 2013 field, two near the February 2019 field and three near the January 2020 field. The 2019 query used the earlier Paranal approximation (`309`). The VST orbit calculations use [station X11](https://ssp.imcce.fr/webservices/data/displayIAUObsCodes.php). These are historical checks, separate from the five-epoch MPC comparison above.
