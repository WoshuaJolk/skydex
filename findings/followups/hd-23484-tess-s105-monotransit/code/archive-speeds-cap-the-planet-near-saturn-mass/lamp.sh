#!/bin/bash
# lamp spectrum (fibre 2) that goes with one FEROS spectrum: 68 MB package, one file of 0.8 MB kept
d=$1; n=$(echo $d | tr : _); [ -s lamp/$n.fits ] && exit
u=$(curl -s -m 60 "https://archive.eso.org/datalink/links?ID=ivo://eso.org/ID?$d" | tr '\n' ' ' | sed 's/<TR>/\n/g' | grep '#auxiliary' | grep -o 'ID?ADP[^<&"]*' | grep -v "$d" | head -1 | sed 's/ID?//')
[ -z "$u" ] && { echo "$d no package"; exit; }
t=$(mktemp -d -p anc); curl -sf -m 300 "https://dataportal.eso.org/dataPortal/file/$u" | tar xz -C $t --wildcards --no-anchored '*.1082.fits' 2>/dev/null; f=$(ls $t/*.1082.fits 2>/dev/null | head -1); [ -n "$f" ] && mv "$f" lamp/$n.fits || echo "$d $u failed"; rm -r "$t"
