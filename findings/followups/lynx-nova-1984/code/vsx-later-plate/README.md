# Files for the follow-up on the nova of 1984 in Lynx

`python3 check.py` counts the numbers of the text again from the tables here (plain Python, no network).

| File | What it holds |
|---|---|
| `harvard_plates.csv` | Harvard's automatic brightness (DASCH, Data Release 7) on the plates of October 1984 to April 1985, filed under two catalog stars. An empty brightness means: the program found nothing there. `jd_middle` is the middle of the exposure, with the correction to the Sun where a star was found, without it (up to 7 minutes less) where none was |
| `spectra.csv` | Two pieces of the three Sloan spectra of the star, around the oxygen and hydrogen lines, and the same of Nova Serpentis 1948 (CT Ser: two from Sloan, one from DESI). Wavelengths in vacuum, angstroms |

## How the two lists fit together

- **VSX**, entry 132307, `SDSS J074716.81+424849.0`: maximum 10.800, band pg, epoch 2446052.81000, type UG/IBWD, minimum 17.3 (g). Read on 30 December 2026 in VizieR's table B/vsx, version of 18 October 2026.
- **Harvard, filed under APASS J074716.4+424856** (9 arcseconds from the star): first brightness of the outburst 10.85 at 2446052.81416, plate dnb04469. No later plate is brighter.
- **Harvard, filed under APASS J074713.6+424907** (magnitude 15.0, 40 arcseconds away): 8.83, 10.35 and 9.27 on the plates dnb04441, dnb04442 and dnb04457 of 25 and 27 November, with the image within 4 arcseconds of the nova's star. On other plates that neighbor itself was measured, at 14.6 to 15.0. The automatic brightness isn't reliable for images this large. The page's own comparison with Tycho stars gives 8.6, 8.7 and 9.0.
- **Not shown:** who made VSX's entry, when, and from which source. It could be read off the plate or taken from another list that used it.

To ask again: `https://api.starglass.cfa.harvard.edu/public/dasch/dr7/`, first `querycat` with `{"refcat": "apass", "ra_deg": 116.819997, "dec_deg": 42.81362, "radius_arcsec": 60}`, then `lightcurve` with `{"refcat": "apass", "gsc_bin_index": 141904143, "ref_number": N}` and N = 407471641424856 or 407471361424907. The page's `measure.py` asks the same service.

## Hydrogen and oxygen

Strength means the light above a straight line drawn through both sides of the line, in angstroms. The errors come from the scatter beside it. Three programs gave 3.2 to 3.3, 4.9 to 5.4 and 4.5 to 4.9 for hydrogen alpha, so the choice of the straight line matters by up to 0.5. `check.py` holds one of them, and its values stand in the text.

- **Not helium instead:** ionized helium has a line 2.6 angstroms beside hydrogen alpha. It should be far weaker than helium's line at 4687, but the light we see is 1.8 to 7.7 times as strong as that one (measured in the whole spectra, not in the pieces here).
- **Oxygen:** gas around an old nova would show a pair at 4960 and 5008, the second three times as strong. The little light near 5008 is most likely helium's line at 5017. At 4960 there is nothing, in this star or in Nova Serpentis 1948.

## Sources

- VSX: Watson, Henden and Price 2006, through VizieR (CDS, copy in South Africa). VSX's rules for types: https://www.aavso.org/vsx/index.php?view=about.vartypes , read in the copy at https://fsalvaggio.altervista.org/?p=949
- Papers VSX names for the star: Downes and others 2001 (not read) and 2005 (read as VizieR's V/123A: type NL, no year of outburst), Drake and others 2009 (read as arXiv:0809.1394: the star isn't named)
- Szkody and others 2002, arXiv:astro-ph/0110291, table 2: hydrogen alpha 3.3 angstroms in December 2000
- Spectra: Sloan Digital Sky Survey (Data Release 17) and DESI (Data Release 1), through SPARCL at NOIRLab's Astro Data Lab
- This work has made use of data provided by Digital Access to a Sky Century @ Harvard (DASCH), which has been partially supported by NSF grants AST-0407380, AST-0909073, and AST-1313370. Work on DASCH Data Release 7 received support from the Smithsonian American Women's History Initiative Pool.
