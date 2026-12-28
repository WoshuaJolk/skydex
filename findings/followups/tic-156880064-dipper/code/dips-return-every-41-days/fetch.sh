#!/bin/sh
# ZTF DR24 light curves of the star and 30 neighbours (stars.txt: id ra dec). alerts.csv comes from https://api.alerce.online/ztf/v1/objects/<object>/lightcurve
mkdir -p zc
(echo "star 305.896838 -8.071953"; cat stars.txt) | while read id ra de; do curl -sL -m 80 "https://irsa.ipac.caltech.edu/cgi-bin/ZTF/nph_light_curves?POS=CIRCLE+$ra+$de+0.00035&BAD_CATFLAGS_MASK=32768&FORMAT=CSV" -o zc/$id.csv; done
