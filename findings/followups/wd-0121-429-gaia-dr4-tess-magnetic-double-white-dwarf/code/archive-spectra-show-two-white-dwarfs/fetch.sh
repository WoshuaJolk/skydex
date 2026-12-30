#!/bin/bash
# WD 0121-429: raw SOAR/Goodman frames of 2011 (NOIRLab) and VLT/FORS2 frames of 2024 and 2025 (ESO)
mkdir -p soar vlt; python list.py
xargs -P 4 -L1 bash -c 'curl -s -L -o soar/$0.fz https://astroarchive.noirlab.edu/api/retrieve/$1/' < list.txt
cat allsci.txt arcs.txt | xargs -P 4 -I{} bash -c 'curl -s -L "https://dataportal.eso.org/dataPortal/file/{}" | gunzip -c > "vlt/{}.fits"'
