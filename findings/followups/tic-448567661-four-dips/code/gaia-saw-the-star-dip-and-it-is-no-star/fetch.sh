#!/bin/sh
# Public data for TIC 448567661
G="https://irsa.ipac.caltech.edu/cgi-bin/Gator/nph-query?spatial=cone&radunits=arcsec&objstr=211.595886+-69.821012&outfmt=1&catalog=gaia_dr3_source"
curl -s "$G&radius=90&selcols=source_id,ra,dec,phot_g_mean_mag,bp_rp,parallax,pmra,pmdec,ruwe,phot_variable_flag" > g.tbl
mkdir -p ep tc prf
python3 ep.py 5846221006993914240 5846221011309673728 5846221011309674240 $(cat ball.txt)   # Gaia DR4 visits
python3 rv.py            # Gaia DR4 velocities
python3 tget.py; python3 hdr.py    # TESS cutouts
# official TESS star shapes: https://archive.stsci.edu/missions/tess/models/prf_fitsfiles/start_s0004/camX_ccdY/
# save the files listed as F in pos2.py as prf/X-Y-row-col.fits
