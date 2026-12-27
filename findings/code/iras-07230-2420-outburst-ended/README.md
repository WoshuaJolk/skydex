# IRAS 07230-2420: what each file is

| file | content |
|---|---|
| `check_numbers.py` | works out the brightness numbers quoted on the page from the tables below and prints them |
| `make_figure.py` | draws the figure |
| `brightness.csv` | brightness from 1953 to 2026: plates, 2MASS (Vega), Pan-STARRS (AB), Gaia (Vega), ZTF nightly medians, ZTF images, WISE medians per visit (Vega) |
| `asassn.csv` | ASAS-SN flux in mJy, good exposures only (quality 0, error below 0.6 mJy), as delivered |
| `spherex.csv` | SPHEREx brightness, one row per image, for the star and two comparison stars: fitted star image, and simple aperture |
| `ztf_alerts.csv` | ZTF alerts of object ZTF18adauale from ALeRCE: difference from the reference image, sign -1 means fainter |
| `calcium.csv` | excess light in the calcium lines in Gaia's spectra, stacked by year |
| `midinfrared.csv` | catalogue brightness at 8 to 12 micron, 1983 to 2010 |
| `make_tables.py`, `calcium.py` | how the tables were made; need the raw downloads, which are not attached |

Run `python check_numbers.py` with numpy and pandas; `python make_figure.py figure.webp` also needs matplotlib and pillow.

## How the numbers were made
AI agents did the work: one group found the star, a second agent tried to break the result, a third measured it again without seeing the first numbers, and a fourth recomputed the numbers from the raw tables and measured the SPHEREx images once more with its own code. Where they differ, the page gives a range.

- **How it was found.** Single stars that Gaia saw at steady brightness until January 2020 were compared with SPHEREx images of 2025-26. This star came up in the same comparison; it is not steady in Gaia.
- **Plates.** Digitized Sky Survey scans, calibrated on field stars of Pan-STARRS or SkyMapper; two separate measurements agree within 0.2 mag. The plate values are not simultaneous and the star varied, so they show only how bright it was on those dates. Its red light of 1984 and 1995 (17.1 to 17.4) is no fainter than during the dimming of 2016; the plate of 1980 (i 19.3) and 2MASS (J 17.0 in 1999, when a star with i 15.0 as in 2009 would have J brighter than 15) show the faint state.
- **Pan-STARRS, 30 December 2009.** The catalogue flags these four exposures because some pixels in the star image are marked. Fitted and aperture fluxes agree, and the value equals that of January 2011 (14.99).
- **WISE.** The star was brighter than W1 = 8 until 2018 and partly overexposed; allow 0.05 to 0.1 mag there. Six steady neighbours stay within 0.02 mag from visit to visit.
- **ASAS-SN.** Its g flux is 0.24 mJy lower than ZTF's on the same nights, both when the star is bright and when it is faint. `check_numbers.py` adds that amount. Single values below g of about 18 are close to the noise.
- **ZTF.** The light curve ends in March 2025. From November 2025 to 9 March 2026 we measured the public images. For later dates there are only the alerts: they compare new images with a reference made while the star was bright. On 27 December 2026 all of that light was still missing, within the error.
- **SPHEREx.** 1,235 image cut-outs from three visits. Star images were fitted by two agents with separate code (median ratio 1.00 on 48 shared images); the aperture values come from a third. The three agree within 4 to 8 percent. SPHEREx and WISE bands differ, so a comparison between the two is good to about 0.1 mag.
- **Dust.** For ordinary dust, 4.2 mag of dimming in r comes with 0.3 to 0.4 mag at 3.4 micron and about 1.4 to 1.7 mag of reddening in g-r, depending on the extinction law. Measured: 2.3 mag and 0.2 mag.
- **8 to 12 micron.** IRAS 1983: 0.27 Jy at 12 micron. MSX 1996-97: 0.18 Jy at 8.3 micron. AKARI 2006-07: 0.38 Jy at 9 micron. WISE 2010: 0.94 Jy at 12 micron. The bands differ, but the star was a clear dust source long before 2009. The IRAS position (111.29441, -24.43853; error ellipse 29 by 7 arcsec, long axis at 102 degrees) is 42 arcsec from the star, at 104 degrees, so nearly along the long axis. In AllWISE the brightest other source within 2 arcmin of the IRAS position has 0.011 Jy at 12 micron.
- **Dimming of 2015 to 2017.** From March 2016 to June 2017, 41 of 43 Gaia passes were fainter than G 16 (median 16.8), against 14.3 in 2018-19. BP-RP was 2.2 against 2.1.
- **Other dips in the bright phase.** Below the brightest value in the same band: g 2.9 mag on 1 February 2011, y 2.3 mag on 18 October 2011 and again in late October 2013 (Pan-STARRS). From 22 September to 8 October 2020 ASAS-SN hardly saw the star: 0.13 +- 0.11 mJy, so g was fainter than about 17.2, against 15.5 in autumn 2018.
- **Distance.** Gaia DR4 gives a parallax of 1.42 +- 0.07 mas, but its fit is poor (RUWE 3.9), so the page gives no distance. The cloud Lynds 1664 is put at about 1.5 kpc by Magakian et al. 2016; they discuss values up to 2.1 kpc.

## Not done
SIMBAD and the VSX website were offline on 27 December 2026 (the VizieR copy of VSX was used). The Transient Name Server, the list of variable WISE sources by Kang et al. (arXiv:2511.22071) and the WISE Transients Project catalogue (De et al., arXiv:2611.38160) were not searched.
