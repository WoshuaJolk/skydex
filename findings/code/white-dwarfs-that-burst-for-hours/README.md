# White dwarfs that burst for hours to days: what each file is

TESS times are BTJD (BJD - 2457000, TDB). ATLAS and ZTF times are UTC minus 2457000 days, without the shift to the solar system's centre (at most 8 minutes).

| File | Content |
|---|---|
| tess_igrj12123.csv | IGR J12123-5802 in TESS, change of its light in electrons per second, 30-minute means: sectors 10, 11, 37, 38 from 2-minute pixels, 64, 100, 101 from full-frame images |
| tess_igrj12123_onsets.csv | the hours around the start of four bursts, 10-minute means |
| atlas_igrj12123.csv | ATLAS difference images: extra light over the reference image of the survey, its error, and its place relative to the star where it is brighter than 5 sigma |
| neighbours_igrj12123.csv | the nearest Gaia stars |
| outbursts_v1323her.csv | ATLAS (our photometry of the public images) and ZTF (its own catalogue; last column: our measurement of the same image) |
| tess_v1323her.csv, tess_hs2205.csv, tess_pucma.csv | 20-minute means of the light in the official aperture (SAP_FLUX), divided by the share of the star's light that falls into it |
| bursts_v1323her.csv | peak times of the 19 short bursts, and whether Bruch (2025) lists them |
| ztf_v1323her_short_bursts.csv | ZTF images inside two short bursts, one image a day later, and the usual magnitude |
| tess_atlas_pairs.csv | TESS within 5 minutes of each ATLAS image |
| tess_headers.csv | the 2-minute files used and the two light shares from their headers |
| stars.csv | positions and distances |
| published_bursts.csv, control_bursts.csv | values from arXiv:2402.00553 and arXiv:2612.31075, and our measurement of six of those stars |
| verify.py, make_figure.py | recompute the numbers (standard library), draw the figure (numpy, matplotlib, Pillow) |
| searches.json | log of the searches |

## How the numbers come about
- **TESS, IGR J12123-5802.** In every frame the mission's response function was fitted at the star's place, together with small shifts of the image and a tilted background. A sum over 3 x 3 pixels gave the same bursts. verify.py draws a straight line through the quiet stretches on both sides of a burst and measures peak (mean of the two highest of three neighbouring steps), times and energy above it.
- **Sector 37** begins during the rise of the burst of 2 April 2021, and stray light is strong there. Its peak depends on the method (161 to 220 electrons per second) and its length is a lower limit.
- **Place.** The burst light lies on the star in TESS (within a few arcseconds) and in ATLAS (0.2 arcseconds on 25 April 2023). The neighbour of G 15.7 at 9.6 arcseconds is excluded by both. No known asteroid brighter than V 18.5 was within half a degree at any of the five dates, as seen from the spacecraft.
- **Energy.** One electron per second is T = 20.44 (4.03e-6 erg/s/cm2 for T = 0); the energy is that in the TESS band, as in arXiv:2402.00553. Distance 2,500 pc (2,300 to 2,750) for IGR J12123-5802, which changes energies by -15 to +21 percent; 1,830 pc (1,695 to 2,013, Bailer-Jones et al. 2021, from Gaia DR3) for V1323 Her.
- **Dust.** Gaia stars near IGR J12123-5802 at its distance have about 1.95 mag of extinction (1.4 to 2.6). That would raise its TESS-band energies about threefold (2.3 to 4.5).
- **Comparison.** The published micronovae have 2.9e37 to 3.3e39 erg and 0.36 to 7 days, the magnetically gated bursts 1.9e35 to 1.3e36 erg. The dwarf novae of the same list have 4.5e36 to 2.1e38 erg, so energy alone does not set the bursts apart from them; they last 2.8 to 7.7 days and peak at 8.0e32 erg/s at most. The peaks of IGR J12123-5802, 1.1 to 4.4e33 erg/s without dust, are brighter than that, but three of the five are below the faintest micronova (micronovae: 1.9e33 to 3.4e34). With 1.95 mag of extinction all five lie among the micronovae.
- **V1323 Her, 2023.** "Less than 1.9 days above half the peak" is the time between the last fainter image before it (ATLAS o) and the first after it (ZTF g); the filters differ.
- **HS 2205+0201 and PU CMa.** A flare is a separate peak more than 0.75 of the floor above it; the floor is the lowest 15 percent within a day on each side. The flares run smoothly into weaker flickering, so their number depends on this limit. TESS and ATLAS also agree after the slow changes are taken off (rank correlations 0.67 to 0.83; only sets of more than five images are used). TESS also saw such flares of PU CMa in sector 33, which is not in the tables.

## Also seen, by one survey alone
- IGR J12123-5802: ATLAS on 4 July 2025 (1,536 uJy in o, four images); Gaia on 3 December 2016 and 11 December 2019.

## Limits
- No spin period was found in IGR J12123-5802: any signal between 4.1 and 72 minutes above about 2 percent of its light would have been seen. Its magnetism is unproven.
- Between the bursts the star wanders by about 20 percent, and weaker flares of up to half the height of the faintest burst occur.
- No check for asteroids was made for HS 2205+0201 and PU CMa; their many flares all lie on the star.
- The distance of HS 2205+0201 is uncertain (about 3,000 pc from Gaia DR3, 4,300 from DR4), and its published orbit of 4.99 hours does not fit its colour and brightness; we give no energies for it.
