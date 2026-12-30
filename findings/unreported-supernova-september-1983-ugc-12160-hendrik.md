---
id: unreported-supernova-september-1983-ugc-12160-hendrik
name: 'Unreported probable supernova of September 1983 in UGC 12160'
short_description: 'A star-like point of V = 14.8 on a Palomar plate of 5 September 1983; Harvard plates show it in the same week'
claim: 'A Palomar Quick-V plate of 5 September 1983 shows a star-like point of V = 14.8 in the spiral galaxy UGC 12160, 17 arcsec west and 17 arcsec north of its center. Plates of 1952, 1992 and 1995 and Pan-STARRS show nothing there. Harvard patrol plates of 4 to 9 September 1983, added up, show a point at the same place at 4.3 to 5.6 sigma in three separate measurements, and none in July or early November. At 25.4 Mpc the absolute magnitude is -17.2, or -18.8 with Milky Way dust. This was probably a supernova. It is in no list that I found. There is no spectrum.'
claim_type: discovery
status: candidate
kind: 'supernova candidate on archival plates'
uat:
- Supernovae
- Transient detection
- Spiral galaxies
- Astronomical object identification
moving: false
discoverer: Hendrik (@Ginandstocks)
discovered_date: '2026-12-30'
viewer: figure
images:
  cutout: findings/assets/unreported-supernova-september-1983-ugc-12160-hendrik/context.jpg
  figure: findings/assets/unreported-supernova-september-1983-ugc-12160-hendrik/vn.webp
  cutouts:
  - src: findings/assets/unreported-supernova-september-1983-ugc-12160-hendrik/harvard_light_curve.webp
    label: 'Blue light at this place on Harvard plates, July to November 1983'
  - src: findings/assets/unreported-supernova-september-1983-ugc-12160-hendrik/harvard.webp
    label: 'Sums of Harvard patrol plates in July, September and November 1983'
  - src: findings/assets/unreported-supernova-september-1983-ugc-12160-hendrik/radio.webp
    label: 'Palomar 1983, LOFAR at 144 MHz and today'
  cutout_label: 'UGC 12160 in Pan-STARRS, north up. The outburst was in the box'
  fov_arcsec: 162
coords:
  ra_deg: 340.208856
  dec_deg: 75.169378
  epoch_mjd: 45582
identifiers:
- 'UGC 12160'
- 'SN 1995X (another supernova, 5 arcsec away)'
summary_rows:
- label: 'brightness'
  value: 'V = 14.8 +- 0.1'
  dim: 'own measurement 14.77, search 14.79; compared with stars on the same plate'
- label: 'shape'
  value: 'width 5.1 arcsec'
  dim: 'eight stars of similar brightness have 4.6 to 5.4'
- label: 'absolute magnitude'
  value: '-17.2, or -18.8 with dust'
  dim: '25.4 Mpc (HECATE); E(B-V) = 0.51 toward Cepheus'
- label: 'second observatory'
  value: '5.6, 4.9 and 4.3 sigma in three separate measurements'
  dim: 'sum of five Harvard plates, 4 to 9 September 1983; July 0.3, early November 0.0'
- label: 'course on the Harvard plates'
  value: '2.3 sigma in mid August, 1.8 in early October, nothing from 30 October on'
  dim: 'separate measurement of 137 plates; August and October are hints only'
- label: 'empty plates'
  value: '1952, 1992, August 1995'
  dim: 'both Palomar sky surveys, blue, red and infrared'
- label: 'radio today'
  value: '1.65 +- 0.12 mJy at 144 MHz'
  dim: 'LoTSS DR3, 0.5 +- 0.7 arcsec from the point; partly extended, link not shown'
reproduce:
  command: uv run --with numpy python findings/code/unreported-supernova-september-1983-ugc-12160-hendrik/reproduce.py
  files:
  - path: findings/code/unreported-supernova-september-1983-ugc-12160-hendrik/reproduce.py
    label: 'Measures brightness and width of the point and checks the empty plates'
  - path: findings/code/unreported-supernova-september-1983-ugc-12160-hendrik/comparison_stars.csv
    label: 'Stars on the same plate'
  - path: findings/code/unreported-supernova-september-1983-ugc-12160-hendrik/plate_1952-08-19.csv
    label: 'Palomar red plate of 1952'
  - path: findings/code/unreported-supernova-september-1983-ugc-12160-hendrik/plate_1983-09-05.csv
    label: 'Palomar Quick-V plate of 1983'
  - path: findings/code/unreported-supernova-september-1983-ugc-12160-hendrik/plate_1995-08-02.csv
    label: 'Palomar red plate of 1995'
  - path: findings/code/unreported-supernova-september-1983-ugc-12160-hendrik/harvard_light_curve.csv
    label: 'Harvard light curve from the separate measurement'
  repo: null
  data_inputs: 'Digitized Sky Survey plates; Harvard plates (DASCH); Pan-STARRS; LoTSS; Gaia'
credit:
  observed_by: 'Palomar Observatory and STScI (plates); Harvard College Observatory (DASCH); Pan-STARRS (image); LOFAR'
  measured_by: Hendrik (@Ginandstocks) with Claude (Anthropic)
  found_by: 'Hendrik (@Ginandstocks) with Claude (Anthropic), while comparing old plates of nearby galaxies in random order'
data:
  survey: 'Digitized Sky Survey'
  release: 'Quick-V, POSS-I and POSS-II'
  usage_rules: Public data; reduced extracts and small images
known_check:
  date: '2026-12-30'
  sources:
  - 'Skydex main branch'
  - 'Latest Supernovae list (Rochester), all entries of 1983 and all of UGC 12160'
  - 'CBAT and Asiago lists'
  - 'NED (SIMBAD through a mirror)'
  - 'OpenAlex and arXiv'
  result: 'UGC 12160 is listed with one supernova only, SN 1995X, 5 arcsec from this position and twelve years later. No entry for 1983 was found.'
reported_to: not yet
---

## Plain-language summary

On 5 September 1983 a camera on Palomar Mountain photographed the galaxy UGC 12160 while a new star outshone its core. It was gone on later plates, and apparently nobody noticed. Photographs from Harvard show it in the same week. It was probably an exploding star, about 83 million light-years away.

## Methods

The search subtracted later plates from older ones for nearby galaxies. I measured the point again from the public plate scans with separate code, against Gaia stars converted to V. The Harvard sums come from the search. A second analysis with separate code measured 137 single plates.

## Results

- **A real point of light.** It is as sharp as stars of the same brightness, and two observatories saw it in the same week.
- **Bright enough for a supernova.** Novae in other galaxies are thousands of times fainter.
- **Not SN 1995X.** That supernova exploded twelve years later, about 5 arcsec to the east.

## Discussion

- **One sharp plate, no spectrum.** The type is unknown.
- **Distance.** Most sources in NED give 24.5 to 26.4 Mpc, one study 14.4 Mpc (Crowther 2013). At the smaller distance the outburst would be 1.2 mag less luminous.
- **Type.** The light curve fits type Ia, bright type II and type IIn equally well. An ordinary II-P would be too faint.
- **Radio source.** It lies about 5 arcsec from SN 1995X and does not belong to it. That it is the remnant of 1983 is not shown.
- **The Harvard signal is weak.** All five plates of early September are positive, and none of 20,000 random groups of plates is as strong. It lies on faint galaxy light that reaches 2.3 sigma in other years, too.
- **A nova of the Milky Way** right in front of the galaxy is unlikely but not ruled out. No star is cataloged there today.
- **Asteroid.** No known one was within 6 arcmin, and a moving object would not appear on plates of several nights.

More plates from the autumn of 1983, for example from Sonneberg or Asiago, could give the light curve.
