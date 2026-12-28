#!/bin/sh
# TESS full-frame cutout for stars.py (466 MB)
mkdir -p tc && curl -sL "https://mast.stsci.edu/tesscut/api/v0.1/astrocut?ra=82.795155&dec=-1.903428&y=31&x=31&units=px&sector=98" -o tc/98.zip
