---
id: grb-240403b-optical-flash-in-tess-images-hendrik
name: 'GRB 240403B: optical flash of magnitude 11.5 found in TESS images, position good to 2 arcsec'
short_description: 'A gamma-ray burst with a position error of 6 degrees left a bright flash in TESS images that starts in the same frame'
claim: 'An optical transient in TESS sector 77 is very likely the counterpart of the long gamma-ray burst GRB 240403B (Fermi trigger 733808041, 2024-04-03 03:33:51 UTC). It is absent in five frames before the burst, appears in the 200-second frame that contains the trigger, reaches magnitude 11.5 (tied to Gaia RP) between 1.2 and 4.5 minutes after it, and then fades with a power-law slope of about -1.4 to -1.6. The position is RA 216.8782, Dec +40.8442 with an error of about 2 arcsec. Only TESS recorded it.'
claim_type: discovery
status: candidate
kind: 'optical counterpart of a gamma-ray burst'
uat:
- Gamma-ray bursts
- Transient sources
moving: false
discoverer: Hendrik (@Ginandstocks)
discovered_date: '2026-12-31'
viewer: figure
images:
  cutout: findings/assets/grb-240403b-optical-flash-in-tess-images-hendrik/context.jpg
  figure: findings/assets/grb-240403b-optical-flash-in-tess-images-hendrik/flash.webp
  cutout_label: 'The position in the box, DESI Legacy Surveys, north up'
  fov_arcsec: 90
coords:
  ra_deg: 216.8782
  dec_deg: 40.8442
  epoch_mjd: 60403.151
identifiers:
- 'GRB 240403B'
- 'bn240403149'
- 'Fermi trigger 733808041'
summary_rows:
- label: 'frame with the trigger (-2.2 to +1.2 min)'
  value: '412 +- 44 e/s, 9 sigma'
  dim: 'magnitude 13.7, averaged over the frame'
- label: 'next frame (1.2 to 4.5 min)'
  value: '3171 +- 50 e/s, 63 sigma'
  dim: 'magnitude 11.5, tied to Gaia RP of nearby stars'
- label: '4.5 to 7.8 min'
  value: '1023 +- 58 e/s'
  dim: 'magnitude 12.7'
- label: '7.8 to 11.2 min'
  value: '514 +- 59 e/s'
  dim: 'magnitude 13.5'
- label: 'decay slope'
  value: '-1.4 and -1.6'
  dim: 'between the three frames after the trigger'
- label: 'place on the Fermi map'
  value: 'inside the 51 percent region'
  dim: 'GBM HEALPix map'
- label: 'quiescent source within 2 arcsec'
  value: 'none, g > 24.5, r > 23.7'
  dim: 'DESI Legacy Surveys DR9'
reproduce:
  command: uv run --with numpy python findings/code/grb-240403b-optical-flash-in-tess-images-hendrik/reproduce.py
  files:
  - path: findings/code/grb-240403b-optical-flash-in-tess-images-hendrik/reproduce.py
    label: 'Measures the flux in the 15 cutouts and the decay slope'
  - path: findings/code/grb-240403b-optical-flash-in-tess-images-hendrik/cutouts.csv
    label: '31 x 31 pixel cutouts of 15 TESS full-frame images with file times'
  - path: findings/code/grb-240403b-optical-flash-in-tess-images-hendrik/lightcurve.csv
    label: 'Flux with a star-shaped profile fit, 15 frames'
  repo: null
  data_inputs: 'TESS sector 77 full-frame images, camera 1, CCD 2; Fermi GBM catalog and localization map; DESI Legacy Surveys DR9; Gaia DR4'
credit:
  observed_by: 'TESS; Fermi'
  measured_by: Hendrik (@Ginandstocks) with Claude (Anthropic)
  found_by: 'Hendrik (@Ginandstocks) with Claude (Anthropic), search for new points of light in TESS images right after gamma-ray bursts'
data:
  survey: 'TESS'
  release: 'public full-frame images, 200 s, April 2024'
  usage_rules: Public data; reduced extracts and small images
known_check:
  date: '2026-12-31'
  sources:
  - 'Skydex main branch'
  - 'GCN Circulars archive'
  - 'TNS'
  - 'ZTF alerts through ALeRCE'
  - 'Fermi GBM burst catalog'
  - 'OpenAlex, arXiv and Zenodo'
  result: 'The burst is in the Fermi GBM catalog (bn240403149, error radius 5.8 deg) and in GCN 36032 (Glowbug). MASTER searched fields about 10 deg away (GCN 36014). No position, optical counterpart, redshift or host was found (31 Dec 2026) in the GCN archive, TNS, ALeRCE, arXiv, OpenAlex, Zenodo or Skydex, nor in Jayaraman et al. (2024, 2025) and Roxburgh et al. (2024) on bursts in TESS. Not readable: the MIT thesis of R. Jayaraman (2025) and the Konus-Wind and IPN pages. TESS caught other poorly localized bursts before, for example GRB 231106A (GCN 35047) and GRB 261026B (GCN 46441).'
reported_to: not yet
---

## Plain-language summary

Fermi registered a gamma-ray burst in April 2024 but could only tell the rough direction. TESS happened to be filming there. Its images show a new point of light that flares up in the same moment and fades within minutes. This gives the burst a precise position for the first time, as far as we found.

## Results

- **Right time.** Nothing is seen in five frames before the burst. The light starts in the frame that contains it.
- **Right place.** The position lies inside the smallest region that holds 51 percent of the probability on the Fermi map.
- **Real source.** The flash has the shape of neighboring stars and stays at the same position in the frames bright enough to measure it. Two separate programs find it in the original images.

## Discussion

- **Flare star.** Very unlikely. Deep images show no source within 2 arcsec, so a star would have had to brighten by more than 12 magnitudes.
- **Brightness.** The burst was rather weak in gamma rays (1.3e-6 erg/cm2) for so bright a flash.
- **Host.** A faint blue galaxy (r about 21.3) lies about 4 arcsec away. A chance neighbor is possible. A spectrum would give a likely distance.
- **Time stamps.** TSTART in these files is barycentric. For UTC, 4.98 minutes and 69.2 seconds have to be subtracted. The files are flagged for stray light and have no usable sky coordinates, so the position uses the solution from later in the sector, checked with Gaia stars.
- **Late frames.** Values after about 15 minutes depend on the background model.
