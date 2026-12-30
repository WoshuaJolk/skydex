#!/bin/bash
# public data, no login needed; tap.py is a small client of the Gaia archive
B=https://raw.githubusercontent.com/macrogrants/skydex/main/findings/code/gaia-dr4-rv-vet-24-short-period-orbits; mkdir -p ea sp
for f in dr4_31_flagged.csv dr4_24_epochs.json; do curl -s -o $f $B/$f; done
tail -n +2 dr4_31_flagged.csv | cut -d, -f1 > ids.txt; I=$(paste -sd, ids.txt)
xargs -P6 -I{} bash ea.sh {} < ids.txt
python3 tap.py nss.csv "SELECT * FROM gaiadr4.nss_two_body_orbit WHERE source_id IN ($I)"
python3 tap.py src.csv "SELECT source_id,ra,dec,phot_g_mean_mag,bp_rp,ruwe,ipd_frac_multi_peak,ipd_gof_harmonic_amplitude,radial_velocity,parallax,pmra,pmdec FROM gaiadr4.gaia_source WHERE source_id IN ($I)"
