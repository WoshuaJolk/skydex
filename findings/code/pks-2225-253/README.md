# PKS 2225−253

Run check.py with Python 3 for the two ratios and the optical separations. Measurements are in mJy. The 1999 uncertainties are scan jackknifes, the 2003 uncertainties are statistical fit errors. The overlapping 1999 bands are correlated. The higher band retained only five channels. The 8.64 GHz fit is particularly sensitive to phase fluctuations. An independent phase transfer on the same data gave about 0.75 mJy at 8.64 GHz and 1.49 mJy at 4.8 GHz.

## Telescope files

Use [ATOA](https://atoa.atnf.csiro.au/query.jsp) to retrieve the following RPFITS files, including calibrators. A free OPAL login is required. Keep them in a folder named Verified. For each reduction make a fresh sibling folder and copy the code into it. MIRIAD 2026.12.02 must be on PATH. Python dependencies are NumPy, SciPy, Astropy, pandas, matplotlib and requests.


```
1999-07-28_1142.C810
1999-07-28_1146.C810
1999-07-28_1151.C810
1999-07-29_1338.C810
1999-07-29_1343.C810
1999-07-29_1945.C810
2003-01-25_2205.C1135
2003-01-25_2220.C1135
2003-01-25_2336.C1135
2003-01-25_2341.C1135
2003-01-26_0208.C1135
2003-01-26_0901.C1135
```

Run sh reduce1999.sh then python3 stability.py. C810.csv lists RACS-mid components within 0.6 degrees of the field centre from CASDA AS110.racs_mid_components_v01. We used corrected declinations and ranked the components by peak times a Gaussian beam response of 33 arcminutes FWHM. Exclude the central arcminute and solve simultaneously for the amplitudes of 60 and then 130 neighbouring components. The target is fixed at the average VLASS position, 337.129528°, −25.131859°, so this fit cannot independently locate the source. The single-source UVFIT values in the initial log are biased high. In stability.py the 60-component fits gave 8.47 and 8.48 mJy. With 130 components they gave 8.08 and 8.64 mJy. The leave-one-scan-out errors exclude field model and flux scale systematics.

Run sh reduce2003.sh ../Verified then python3 summarize2003.py. The primary calibrator was 1934−638 for both projects. Phase calibrators were 2245−328 and 2255−282 respectively. The 2003 code flags a bad 4.8 GHz antenna response on CA03. Early and late 4.8 GHz fits gave 1.56 and 1.49 mJy. Their positions differ by 0.36 arcsec. The 8.64 GHz halves differ by about 1.14 arcsec in declination. The 2003 measurements are primary-beam-corrected point fits. The radio panels show undeconvolved ATCA images and the 2023 June 8 NRAO VLASS Quick Look image. Each panel spans 20 arcseconds and is scaled by its own noise.

## Optical position

Run images.py, gaia.py, fit.py, summary.py and figure.py in order with Python 3 in a fresh copy of this directory. The files fits.csv and positions.png are outputs. The optical reference is the PS1 stack at 337.12940934°, −25.13152569°. Subtract median shifts relative to three or four Gaia DR3 field stars per image. We did not propagate Gaia proper motions. The data comprise Legacy Surveys DR10 g, i and z and Pan-STARRS DR1 g, r, i, z and y from CDS HiPS. The Legacy r image was blank. The adopted position is the component-wise median of 180-degree symmetry fits within 3 arcseconds. The eight-band range describes consistency across filters, not absolute astrometric uncertainty. The wider 12-arcsecond fit gives a 1.33-arcsecond separation. An elliptical Gaussian fit within 3 arcseconds gives 1.08 arcseconds.

## Earlier measurements

Parkes values are from Wall, Wright & Bolton (1976), also discussed in [Sadler et al. (2002), section 5.2](https://arxiv.org/pdf/astro-ph/0106173#page=9). The NVSS row uses the catalogue value for J222830−250755. The RACS-mid row uses the integrated flux for RACS_2228-23_2172, SBID 20329. No spectral correction has been applied across nearby frequencies.

## Survey comparison

The original search covered 5,064 brighter catalogue entries and an exploratory extension of 3,131 fainter entries. PKS 2225−253 was in the extension. This selection cannot be used to estimate an event rate. The earlier 47-source list was unavailable for verification, so the text uses a new selection. Run fetch.py and controls.py in a fresh working directory with requests, pandas, NumPy and Astropy. Start with NVSS sources within one degree, integrated flux at least 5 mJy, upper limits on both fitted axes and no second NVSS object within 60 arcseconds. Require one RACS-mid component within 10 arcseconds. Of 71 candidates, 21 had multiple matches. The supplied controls.csv contains all 50 unique matches, including the target. Require flag 0 (unresolved) and n45 equal to 1 (no other RACS component within 45 arcseconds). Excluding NVSS 222830-250755 leaves 23 comparisons. The wider set of 49 neighbours gives a minimum ratio of 0.419. Both samples were selected after noticing the target. They check for a survey-wide difference and do not measure a transient rate.

Sadler et al. give 11.7 mJy. We used VizieR VIII/65 integrated S1.4 = 11.4 ± 0.6 mJy. The RACS-mid primary catalogue entry uses field scan start MJD 59208.38045355 (2020-12-25 UTC). The separate 25 arcsec catalogue entry RACS_2228-23_1658 at the same epoch is flagged resolved, centred about 5 arcseconds away and gives 2.591 ± 0.608 mJy integrated. It is a resolution check on the same data, not an independent epoch or an exact match to the NVSS beam. The photometric uncertainty treats the quoted survey errors as independent. The optical filter range and radio time split are sensitivity checks, not a confidence interval. A larger 12 arcsec optical aperture moves the offset to 1.33 arcsec.

Run vlass_download.py beside uris.csv and then vlass_fit.py in the same folder. The fits use the restoring beam shape and report peak brightness and local noise. VLASS Quick Look peaks of unresolved sources approximate flux density. The four epochs are weak, especially the second and fourth. Their median is 0.95 mJy/beam. With an approximate spectral index of −1 this corresponds to 1.06 mJy at 2.7 GHz, giving a ratio near 217. The unadjusted ratio is 241. Parkes and VLASS have very different beams and frequencies. Treat 200 as a rough scale. The old Parkes position is about 34 arcseconds from the galaxy. The separate NVSS to RACS-mid comparison does not rely on this association.

[Supporting ATCA and VLASS images](../../assets/pks-2225-253/radio.webp)
