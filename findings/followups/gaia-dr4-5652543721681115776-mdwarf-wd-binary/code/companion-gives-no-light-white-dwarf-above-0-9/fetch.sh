#!/bin/bash
# The star: raw Gaia DR4 passes and speeds; DR3 scan-angle flag of it and its neighbours; 18 test stars with raw passes; table of normal stars
mkdir -p ea; i=5652543721681115776
curl -s -o ea/$i.csv "https://gea.esac.esa.int/data-server/data?FORMAT=csv&RELEASE=Gaia+DR4&DATA_STRUCTURE=DATAMODEL_STANDARD&RETRIEVAL_TYPE=EPOCH_ASTROMETRY&ID=Gaia+DR4+$i"
python tap.py g4.csv "SELECT * FROM gaiadr4.gaia_source WHERE source_id=$i"; python rv.py $i
python tap.py me3.csv "SELECT source_id,ruwe,ipd_gof_harmonic_amplitude,ipd_gof_harmonic_phase,ipd_frac_multi_peak FROM gaiadr3.gaia_source WHERE source_id=$i"
python tap.py nb.csv "SELECT TOP 3000 source_id,phot_g_mean_mag,bp_rp,ruwe,ipd_gof_harmonic_amplitude,ipd_frac_multi_peak,parallax FROM gaiadr3.gaia_source WHERE 1=CONTAINS(POINT('ICRS',ra,dec),CIRCLE('ICRS',131.868069,-25.052331,1.0)) AND phot_g_mean_mag BETWEEN 14.2 AND 14.9"
C="m.source_id,m.m1,m.m2,m.fluxratio,m.fluxratio_lower,m.fluxratio_upper,m.combination_method,n.period,n.eccentricity,n.semi_major_axis,n.parallax,n.solution_type FROM gaiadr4.nss_masses AS m JOIN gaiadr4.nss_two_body_orbit AS n ON m.source_id=n.source_id"
python tap.py bin.csv "SELECT TOP 400 $C WHERE m.fluxratio>0.05 AND n.semi_major_axis>4 AND n.parallax>8"
python tap.py dark.csv "SELECT TOP 400 $C WHERE m.fluxratio<0.02 AND m.fluxratio_upper<0.04 AND n.semi_major_axis>8 AND n.parallax>7 AND n.period<2100"
curl -sL -o mam.txt https://www.pas.rochester.edu/~emamajek/EEM_dwarf_UBVIJHK_colors_Teff.txt
python pick.py
