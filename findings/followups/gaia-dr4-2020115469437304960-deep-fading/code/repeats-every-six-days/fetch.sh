#!/bin/sh
# ZTF DR24 light curves of the star and 24 neighbours (list in ctl.txt: id ra dec)
mkdir -p zc
while read id ra de; do curl -sL -m 80 "https://irsa.ipac.caltech.edu/cgi-bin/ZTF/nph_light_curves?POS=CIRCLE+$ra+$de+0.00035&BAD_CATFLAGS_MASK=32768&FORMAT=CSV" -o zc/$id.csv; done < ctl.txt
