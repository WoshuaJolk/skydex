# TESS files used by odds.py (public, MAST). Unzip the two cutouts and name them s4_tp.fits and s31_tp.fits
U="https://mast.stsci.edu/api/v0.1/Download/file?uri=mast:TESS/product"
curl -sL -o s105_tp.fits "$U/tess2026164183000-s0105-0000000144537883-0307-s_tp.fits"
curl -sL -o s106_tp.fits "$U/tess2026192185000-s0106-0000000144537883-0308-s_tp.fits"
curl -sL -o s107_tp.fits "$U/tess2026221103959-s0107-0000000144537883-0309-s_tp.fits"
for s in 4 31; do curl -sL -o cut$s.zip "https://mast.stsci.edu/tesscut/api/v0.1/astrocut?ra=51.085347&dec=-26.988691&y=11&x=11&sector=$s"; done
