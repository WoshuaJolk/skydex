#!/bin/bash
# EPIC 246429212: entry's tables, Gaia DR4, K2 (three light curves, pixels, neighbours), SDSS spectrum, solar atlas, raw SOAR frames
mkdir -p entry k2/ctl soar phx; cp ../../../../code/j2309-0004-heavy-companion/* entry/
b=https://archive.stsci.edu
curl -sL -o k2/sff.fits $b/hlsps/k2sff/c12/246400000/29212/hlsp_k2sff_k2_lightcurve_246429212-c12_kepler_v1_llc.fits
curl -sL -o k2/ev.fits $b/hlsps/everest/v2/c12/246400000/29212/hlsp_everest_k2_llc_246429212-c12_kepler_v2.0_lc.fits
curl -sL -o k2/pdc.fits $b/missions/k2/lightcurves/c12/246400000/29000/ktwo246429212-c12_llc.fits
python getk2.py
curl -s -o gph.csv "https://gea.esac.esa.int/data-server/data?FORMAT=csv&RELEASE=Gaia+DR4&DATA_STRUCTURE=DATAMODEL_STANDARD&RETRIEVAL_TYPE=EPOCH_PHOTOMETRY&ID=Gaia+DR4+2651071282171159808"
curl -s -o sdss.fits https://data.sdss.org/sas/dr17/sdss/spectro/redux/26/spectra/lite/0381/spec-0381-51811-0200.fits
curl -s -o phx/solarfluxintwl.asc http://kurucz.harvard.edu/sun/fluxatlas2005/solarfluxintwl.asc
python noir.py | grep goodman | awk '$5>=1500 || $2=="comp"{print $8,$9}' > soar/list.txt
xargs -P 4 -L1 bash -c 'curl -s -L -o soar/$0.fz https://astroarchive.noirlab.edu/api/retrieve/$1/' < soar/list.txt
