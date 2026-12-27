# Untyped Gaia alerts with a late H-alpha bump: tables and scripts

The tables hold 47 alerts. The 34 of grade A are the ones in the title and claim of the entry; the 13 of grade B are leads. The files and the text below call all of them candidates.

`python3 check_numbers.py` recomputes the counts in the entry (standard library only). `uv run --with numpy python line_fit.py` finds the bump again in the attached spectra with its position left free. `uv run --with numpy,pandas,matplotlib,pillow python make_figure.py OUTPUT.webp` draws the figure.

| File | What it is |
|---|---|
| candidates.csv | The 47 alerts: names, places, grade (A stronger, B weaker), redshift and where it comes from, absolute G magnitudes (H0 = 70, dust of our Galaxy removed, not dust of the host), H-alpha strength, hydrogen against metals in two fits, fading, late infrared brightening, place in the galaxy judged by eye, who reported the event first, and the guess of Gaia's classifier where the alert text gives one |
| late_stacks.csv | Red Gaia spectra of the 47, average of the visits 100 to 450 days after the alert, divided by the instrument response |
| typed_alerts_control.csv | The same rule applied to 139 typed alerts that have a spectrum 100 to 450 days after the alert |
| fading_test.csv | Fading in G between the brightest Gaia visit and days 150 to 250 after the alert, for the candidates and for the typed supernovae Gaia still saw then (of those typed superluminous, only the four listed as hydrogen-poor and Gaia17dby, listed as IIn) |
| line_over_time.csv | Strength of the line in windows of time, in 1e-18 W/m2, from a fit through ESA's instrument model |
| host_redshift_test.csv | Redshift from the line against the nearest galaxy with a spectroscopic redshift within 45 arcsec (DESI DR1, SDSS, NED) |
| infrared_test.csv | Late brightening in WISE: 5 sigma in two or more half-years, 100 to 900 days after the alert, counted in two ways that treat the noise differently (18 and 15 of the 47) |
| at2016iuw_decam.csv | DECam magnitudes of AT 2016iuw, NOIRLab Source Catalog DR2 (column mag_aper2 of the catalogue) |
| brightness.csv, late_spectra.csv | Data of the figure |

## The rule

1. Average of the visits 100 to 450 days after the alert, light from before the alert removed where the source existed. Fit through ESA's instrument model (GaiaXPy): smooth continuum plus H-alpha, H-beta, calcium triplet and other lines at one redshift. H-alpha above 7 sigma, chi2 gain above 40, equivalent width above 30 nm.
2. Absolute G magnitude brighter than -16.5 at 150-250 or 250-350 days (at the object), from Gaia's photometry.
3. Sorting, not a condition for passing: hydrogen against the iron, nickel, cobalt and calcium lines of an old ordinary supernova at redshift below 0.05. Grade A: hydrogen better by more than 20 in chi2, and two or more visits; grade B: the rest. All 47 candidates favour hydrogen in this fit, by 2.1 or more. Two typed alerts pass although it favours metals: SN 2016gxp (-12.4) and SN 2017fck (-1.9).

The rule was written after the first 13 cases had been seen. By then we also knew the brightness at 300 days of some typed alerts (type II -12.7 to -13.0, type IIn -17.2 to -18.0), so the limit of -16.5 was not chosen blind. Step 3 was added after a typed supernova, SN 2016gxp, had been misread. Two alerts that passed were dropped by hand. Gaia19aew: ZTF (Caltech/IPAC, through the SNAD mirror) has it at about r 19.4 before the alert and again from day 150 on, so its late light is its galaxy. Gaia17bqo: only one late visit, and metals fit better. Gaia19ctb was moved from A to B by hand, because its bump is the least certain in the second measurement (5.7 sigma).

## Second measurement

Magnitudes, spectra, line positions and the infrared count were measured again from the raw files with separate code. Magnitudes agree within 0.05. The free fit in line_fit.py agrees with the redshifts of the first fit within 0.007.

The contest of step 3 was repeated with the red spectra alone. Hydrogen wins by more than 20 for 32 of the 34 stronger candidates; the other two are Gaia18afr (6.5, but the redshift of its galaxy agrees) and Gaia18dcw (9.2). Among the 13 weaker ones it wins for Gaia17amr, Gaia16bzq and Gaia19ctb; for the other ten the two explanations fit alike. A cruder test that knows only one line reads the calcium bump of old Ib, Ic and Ia supernovae as H-alpha at redshift 0.11 to 0.16, so for a weak candidate in that range the slow fading is the main argument.

Fading: the one typed Ia, Ib, Ic or IIb that faded as little as the weaker candidates is Gaia16bef, whose first Gaia brightness is from 97 days after the alert (1.6 magnitudes). Gaia18dgk (1.91) and Gaia17cqa (1.99, listed as type II elsewhere) come close. Type Ia supernovae listed with surrounding gas, and SN 2018evt, are counted as "known gas". Three hydrogen-poor superluminous supernovae could be measured: SN 2017egm (2.2 magnitudes), SN 2018hti (3.1) and SN 2016eay (3.7); none of them shows the bump. SN 2019cqc (1.5) is listed as hydrogen-poor too, but see below.

ESA's instrument model smears a sharp line to a full width of about 18 nm at 670 nm and 26 nm at 760 nm.

## Notes on single objects

Redshifts marked "NED galaxy (photometric)" (Gaia18add, Gaia17cko) do not come from a spectrum. Gaia17cmr takes the SDSS redshift of the galaxy it lies in, 0.0602 at 0.8 arcsec; a neighbour at 8.4 arcsec has 0.0694. The one galaxy in host_redshift_test.csv that disagrees lies 34 arcsec from Gaia18bbv and is unrelated. Terwel et al. list AT 2017gpv at redshift 0.025563; NED and the yearly supernova list have 0.0355 for its galaxy, and the line (0.038) agrees with that. Two events were known long before the Gaia alert (Gaia17bus 134 days, Gaia16bud 88 days), so they were older than the days given here.

Spectra of 568 of the 6,581 alerts that have spectra and that Gaia's list calls unknown had been read, long-lived ones first. 178 have a usable average at 100 to 450 days, and 172 of those have no type in the yearly lists either. The list is not complete.

## Typed alerts that pass without being typed IIn or Ia with gas

SN 2018gn (listed as type II) and SN 2019fdr (listed as superluminous) both have published readings as tidal disruption events (arXiv:2312.12015, arXiv:2111.09390). SN 2019cmv and SN 2019meh are listed as hydrogen-rich superluminous supernovae. SN 2019cqc is listed as hydrogen-poor, but a paper of 2026 shows it to be hydrogen-rich (arXiv:2608.30309). SN 2018evt is a type Ia with surrounding gas (arXiv:2211.04423). SN 2016gxp (91T-like type Ia) is wrong: its iron bump was read as H-alpha at 0.13. SN 2018lkg passes and is listed as type IIn, but is probably the active nucleus of UGC 3660, as the Skydex entry supernovae-that-were-something-else argues (it cites arXiv:2403.10398).

Of the 14 typed quasars, blazars and active nuclei none passes, but the 12 with a redshift in the Milliquas catalogue (Flesch 2023, VII/294) lie at 0.26 to 2.9, only two of them nearer than 0.3. So they hardly test the rule.
