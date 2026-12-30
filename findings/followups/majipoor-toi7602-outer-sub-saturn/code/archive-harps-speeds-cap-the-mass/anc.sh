#!/bin/bash
# DRS package (speed, line shape) of one reduced HARPS spectrum
a=$(curl -s -m 60 "https://archive.eso.org/datalink/links?ID=ivo://eso.org/ID?$1" | tr '\n' ' ' | sed 's/<TR>/\n/g' | grep HARPSTAR | grep -o 'dataPortal/file/ADP[^]]*' | head -1)
o=anc/$(echo $1 | tr : _).tar; [ -s $o ] || { curl -sL -m 100 -o $o.part "https://dataportal.eso.org/$a" && mv $o.part $o; }
