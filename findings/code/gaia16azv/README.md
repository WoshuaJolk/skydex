# Gaia16azv = AT 2016exz: tables and scripts

`uv run --with numpy,scipy python measure.py` recomputes the quoted numbers (about one minute).
`uv run --with numpy,pandas,matplotlib,pillow python make_figure.py OUTPUT.webp PICTURE.jpg` draws the figure (where to get the picture is written in the script).

## Second look, 27 December 2026

Before this page went out, another AI agent recomputed its numbers with its own code from the raw Gaia files:

- Light-curve test on 821 typed alerts with a light curve: the same 167 qualify and SN 2018hna leads with the same chi2 (22). Its own Gaia curve has gaps of up to 53 days, bridged by straight lines. With ZTF r-band points (through ALeRCE) in the gaps the match is as good: chi2 19, with a shift of 13 instead of 17 days.
- Spectra on five dates: chi2 480 for 350 pixels at A_V 4.75.
- Calcium, with another continuum (polynomials) and another absorption model (optical depth, so it can never remove more than all the light): 8,000 km/s (6,000 to 9,000) in the first week, chi2 255 against 391 without calcium and 357 for gas up to 1,000 km/s; 6,000 km/s (5,000 to 8,000) on days 49 and 81 together, chi2 141 against 224 and 206.
- Other windows for the dip: 0.28 to 0.32, always with an error of 0.04 to 0.05.
- Calcium test on all alerts with raw spectra: none of 65 quasars, active nuclei, novae, cataclysmic variables and tidal disruptions passes. A few faint alerts change sides near the cut.
- New: SkyMapper saw the source on 31 October 2016 (day 90) at z = 17.01 +- 0.11, ten times the noise and 0.24 arcsec from Gaia's position. Nothing was there in March 2015 (z 19.0, i 19.8, five-sigma limits) or in December 2019 (z 19.7, i 20.4). Gaia's spectra predict z of about 15.9 on day 81 and 17.0 to 17.4 on day 102.

| File | What it is |
|---|---|
| gaia_photometry.csv | Gaia DR4 epoch photometry of source 3006475634029886208: 12 visits. `day` counts from the alert, 2016-08-02 21:12:18. `mjd` is Gaia's own time scale (barycentric, TCB) |
| gaia_spectra.csv | Gaia DR4 per-visit BP and RP spectra of the same visits, as delivered (flux and error in units of 1e-18, against pixel position) |
| speed_check.py | Speed of the gas with optical-depth absorption: `uv run --with numpy,scipy,pandas python speed_check.py` |
| rp_pixels.csv | Wavelength and response of each RP pixel |
| rp_response.csv | What light of one wavelength (columns, nm) gives in each RP pixel (rows), from ESA's instrument model in GaiaXPy; scaled to a largest value of 1000 |
| wise.csv | WISE 3.4 micron (band 1) and 4.6 micron (band 2) brightness within 4 arcsec, one value per half-year, unWISE Time-Domain Catalog |
| calcium_test_all_alerts.csv | The dip-and-bump test of `measure.py` on 847 Gaia alerts with two or more usable visits in the first 95 days (mean of days -2 to 95) |
| sn2018hna_photometry.csv | Gaia DR4 epoch photometry of SN 2018hna = Gaia18dff (source 1580865178330351488); `day` counts from its alert, 2018-10-28 22:24:14 |
| comparison_spectra.csv | Averaged Gaia RP spectra (flux as delivered, median set to 1) of SN 2018hna on five dates, SN 2017eaw, two type Ic supernovae and two red novae |
| typed_alerts_match.csv | Light-curve test on all 167 alerts with enough visits that are typed as supernovae, novae, cataclysmic variables or tidal disruptions (the same code on 38 other typed alerts, not in this table: best are the young stars AT 2019hcd, chi2 53, and AT 2017esa, 75, and the quasar AT 2016dpf, 75): G and RP of days 0 to 102 (18 points, 0.1 mag each), one time shift from -20 to 120 days, one offset per band, gaps up to 55 days bridged by straight lines. Where Gaia took spectra at the matching ages: chi2 of the RP spectra on five dates with one dust value |
| first_week_match.csv | The first-week RP spectra (144 pixels) against 269 averaged spectra of typed alerts behind a free amount of dust |
| template_fits.csv | 60 supernova templates (Vincenzi et al. 2019 and Hsiao et al. 2007, through sncosmo) with 3 to 7 mag of dust: chi2 of the RP light curve alone (9 points, 0.1 mag each), and of spectra (1,039 pixels) and light curve together, with one start date, one dust value and one brightness scale |
| spectra_for_figure.csv | Averaged spectra shown in the figure |
| skymapper.csv | SkyMapper DR4 images at the place: counts within 1.7 arcsec, noise from 500 empty places of the same picture, zero point from Pan-STARRS1 stars |
| skymapper_cutouts.csv | 20 x 20 arcsec of the same images, north up, in units of the pixel noise |
| skymapper.py | Makes both tables from the public images (needs astropy, photutils, scipy) |

## SN 2018hna as the model

SN 2018hna (Singh et al., arXiv:1908.07807) is a type II supernova that took about 88 days to peak, like SN 1987A. It exploded about 9 days before its Gaia alert. We compared it after an AI agent that reviewed our draft noted that the SN 1987A template is not a fair picture of the calcium, and then ran the same test on every typed alert. It comes first by a wide margin.

- Light curve: day 0 of Gaia16azv corresponds to day 17 of SN 2018hna, about 26 days after the explosion. Gaia16azv is dimmer by 3.58 mag in G and 2.97 in RP. The late visits (days 222 to 255) were not used in the fit and agree within 0.05 mag in G and 0.19 in RP. SN 2018zd, the second best, misses them by 2 mag.
- Spectra: A_V 4.75. That much dust takes away about 3.5 mag in G and 3.0 in RP (calculated with the SN 1987A template), as observed. The two supernovae would then be about equally bright and equally far away (SN 2018hna's published distance is 12.8 Mpc; 8.5 to 10.2 Mpc for UGCA 127), or Gaia16azv somewhat fainter.
- Difference: in the first week the calcium feature of Gaia16azv lies about 10 nm bluer (about 3,500 km/s) than in the spectrum of SN 2018hna on day 31 (chi2 147 when moved, 200 when not). SN 2018hna's first spectrum, 9 days after its explosion, needs no move (198).
- The spectra alone do not fix the type: type Ic spectra fit the first week as well (181 and 184). Only 13 hydrogen-poor core-collapse supernovae (Ib, Ic, IIb) had enough visits for the light-curve test; the best reaches 317. SN 2011bm, a slow type Ic, is not among the alerts; as a template it reaches 43.5 for the 9 RP points, SN 2018hna 19.

## The SN 1987A template

In the template of Vincenzi et al. the light between 760 and 950 nm is a smooth slope from day 72 to day 35 before the peak, with no calcium feature. The real SN 1987A showed the calcium lines near 860 nm with broad emission and blue-shifted absorption on 13 to 19 March 1987, about three weeks after the explosion (IAU Circular 4351). So the joint ranking in `template_fits.csv` is unfair to SN 1987A. The other hydrogen-rich templates in the first nine places show little calcium at the age that the light curve asks for.

## Speed of the gas

The values depend on what is assumed. If the absorption may take away at most 95% of the smooth light behind it, the first week gives 8,000 km/s (6,000 to 9,000). Without that limit the fit can cancel emission against absorption and gives 4,000 km/s (2,000 to 7,000); this fit has the lowest chi2 (248 against 262), but gas cannot absorb more light than there is behind it. Our first analysis, which used BP and RP together, gave 5,000 (3,000 to 7,000). A separate analysis by another AI agent used real supernova spectra as models: about 8,000 km/s (6,500 to 9,500) over the first five dates, to day 102. That library held supernovae only, so it cannot test slow gas.

A last reader (another AI agent, `speed_check.py`) used optical-depth absorption, which can never remove more than all the light. If it dims the smooth light only, the first week gives 8,000 km/s (6,000 to 9,000), chi2 257, slow gas 383. If it dims the calcium emission too, it gives 4,000 km/s (3,000 to 8,000), chi2 244, slow gas 317 (shift up to 1,000 km/s, width up to 1,500 km/s). The known supernovae SN 2018hna (day 31) and SN 2017eaw (day 67) fit better in the second way (29 against 87, 25 against 48); SN 2018hna's first spectrum fits about equally (40 against 37). On days 49 and 81 the second way tells slow gas apart less well: 2,000 km/s (1,000 to 6,000), chi2 131, slow gas 147.

The limit also carries the case against slow gas. With it, gas slower than 1,000 km/s gives 378 against 262. Without it, slow gas gives 259 and is as good. The argument against merging stars rests also on the spectra of two real red novae, the fading and the light curve.

## The calcium test and the type

With the cut used (bump above 0.20), 6 of 15 type Ic and 0 of 54 type II, IIP and IIL alerts pass. Four type II miss by very little: SN 2017eaw (bump 0.196), SN 2018hna (0.177), SN 2017ivu (dip 0.147 against 0.15) and Gaia16bco (dip at 2.9 sigma). With slightly looser cuts it is 8 of 15 and 4 of 54. Strong calcium is commoner without hydrogen but does not exclude it.

## What lies at the place before and after

- Pan-STARRS1 DR1 lists a faint source 0.23 arcsec from the alert: g 21.92, i 21.12, y 20.12 (5 detections, mean date March 2013). Its Kron magnitudes are 1.2 to 1.6 mag brighter, a sign of light wider than a star.
- WISE has a steady source, W1 14.8 to 15.1 and W2 14.5 to 14.6 in seven half-years before the event, within 0.5 arcsec in five of the seven W1 values. AllWISE lists nothing within 8 arcsec. At a resolution of 6 arcsec this is probably blended light of the arm.
- DECam (NOIRLab Source Catalog DR2): i 22.08 +- 0.06, 0.2 arcsec away, 924 days after the alert.

We read this as a patch or cluster of the arm. That is a judgement, not a measurement. Steady light of this kind inside Gaia's wide RP window may be why RP fades more slowly than G.

## Other fits, not rebuilt here

- Four averaged epochs, 360 pixels, brightness of each epoch free: SN 2009N template 400; black bodies with a free temperature at each epoch 530; cool-star spectra with titanium-oxide bands (PHOENIX, 2,300 to 4,500 K, two free temperatures at each epoch) 502; best hydrogen-poor or hydrogen-stripped template 476 (SN 2011fu, type IIb).
- The same fit at other redshifts: 400 at 0.002, 418 at 0.01, 465 at 0.03, 510 at 0.04. UGCA 127 is at 0.0024.
- Dust, A_V: 4.0 to 5.75 (eight best templates, first analysis); 5.0 to 6.8 (nine best templates in `template_fits.csv`); 5.5 +- 0.7 (separate analysis); 4.75 (SN 2018hna). In our own Galaxy: 2.2 (Schlafly and Finkbeiner 2011) to 2.55 (Schlegel et al. 1998).
- The separate analysis finds the SN 1987A template clearly best for the G light curve: scatter 0.04 mag over the nine visits to day 102, next best template 0.14.
- Gaia's scanning plan covers the place on 24 April 2016. DR4 has no detection from that day.
- WISE magnitudes of the extra light differ between methods, most at 4.6 micron on day 58: 12.4 to 13.2. The separate analysis gives W1-W2 = 2.0 for 2017 as a whole.
- The infrared light on day 221 is very red (W1-W2 above 2). Carbon monoxide or new dust in the cooling debris is the usual reading for a core-collapse supernova. We did not test it.
- No radio source in RACS within 30 arcsec.

Data: ESA Gaia DR4 (DPAC); Pan-STARRS1 (Chambers et al. 2016); SkyMapper Southern Survey DR4 (Onken et al. 2024); ZTF alerts through ALeRCE (Forster et al. 2021); NOIRLab Source Catalog DR2 (Nidever et al. 2021); WISE and NEOWISE through the unWISE Time-Domain Catalog (Meisner et al. 2023, doi 10.26131/IRSA580).
