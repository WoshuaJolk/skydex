# PSR J1712-1920: its companion star in public images

- `check.py`: works out every number on the page from the files here (about half a minute, no download) and writes `numbers.json`.
- `decam.csv`: 15 public DECam images in g, r, i and z, whatever they show. Two VR images of 2015-02-16 (phases 0.84 and 0.85) were found later and are not included; the star is plain in both once the neighbour is subtracted. One more (i, 2019-05-14, c4d_190514_061846, phase 0.29) is left out because the star lies about 17 pixels from the edge of the detector. `flux_uJy` is the light at the Gaia DR4 position in microjansky; subtract `blank_median` (the same measurement at the same offset from other stars as bright as the neighbour). `err_blank` is the scatter of those places, `err_formal` the error of the fit; the page uses the larger one. `neighbour_uJy` is the star 2.1 arcsec to the east. `off_E`, `off_N`: where a free fit puts the light, in arcsec from the Gaia position (meaningless when the star is not seen).
- `pixels.json`: 49 x 49 pixel cut-outs of the six r images of 150 s. `check.py` measures the star in them again with a simpler fit.
- `ztf.csv`: ZTF points of the neighbour, whose light includes part of the companion's, and of three comparison stars. Times are at the Solar System barycentre.
- `gaia.csv`: all five clean Gaia DR4 visits. Gaia DR4 itself flags the star as variable (`phot_variable_flag`; `vari_summary`: five visits, range 0.64 mag), with no class adopted and no frequency listed.
- `measure.py`: the measurement behind `decam.csv`; its header says which files it needs.
- `make_figure.py`: draws the figure (needs matplotlib and pillow).

Phases use the ATNF catalogue 2.9.0 (orbital frequency 6.309608043e-5 Hz, ascending node MJD 60084.88545055 TDB). Phase 0 is the ascending node of the pulsar.

The star was measured by four AI agents with separately written code. For the bright image of 2014-06-30 they give r 20.78 to 20.86; none detects the star in the image 2.3 hours earlier. For 2024-07-14 they give r 20.9 to 21.1 (`check.py`: 21.0 to 21.1), and that night is 7 to 11 times brighter than 2024-07-15.
