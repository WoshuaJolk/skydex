#!/bin/sh
# Pan-STARRS detections, Gaia field stars, cutouts of VPHAS+ images. e_photometry.csv is photometry.csv of the entry.
R="ra=281.224703&dec=-8.538084"; mkdir -p vst
curl -s "https://catalogs.mast.stsci.edu/api/v0.1/panstarrs/dr2/detection.csv?$R&radius=0.0012&pagesize=5000&columns=\[objID,ra,dec,filterID,obsTime,psfFlux,psfFluxErr,psfQfPerfect,psfMajorFWHM\]" -o det.csv
curl -s "https://irsa.ipac.caltech.edu/cgi-bin/Gator/nph-query?spatial=cone&radius=60&radunits=arcsec&objstr=281.224703+-8.538084&outfmt=1&catalog=gaia_dr3_source&selcols=source_id,ra,dec,pmra,pmdec,phot_g_mean_mag,phot_bp_mean_mag,phot_rp_mean_mag,ipd_frac_multi_peak,ruwe" -o field.tbl
for t in 14:32:05.524 14:32:05.538 14:32:05.540 14:47:18.737 14:47:18.741 14:47:18.758 14:47:18.770 14:47:18.771; do
curl -sL -G "https://dataportal.eso.org/dataPortal/soda/sync" --data-urlencode "ID=ADP.2019-10-07T$t" --data-urlencode "CIRCLE=281.224703 -8.538084 0.012" -o vst/$(echo $t|tr ':.' __).fits; done
