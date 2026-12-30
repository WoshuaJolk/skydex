#!/bin/bash
# public data, no login needed; a few hundred MB of headers
mkdir -p e; B=https://raw.githubusercontent.com/macrogrants/skydex/main/findings/code/hip-11000-b
for f in model.py posterior.json gaia_ccd.csv gaia_dr4_transits.csv radial_velocities.csv coralie.csv; do curl -sf -o e/$f $B/$f; done
python3 zp.py > zp.txt
