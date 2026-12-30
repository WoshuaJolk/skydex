#!/bin/sh
# Run in an empty directory below miriad with MIRIAD already on PATH.
# Pass directory of C1135 files as first argument (default ../../Verified).
set -eu
atlod in="${1:-../../Verified}/*C1135" out=at.uv options=birdie,xycorr,noauto > import.log
uvindex vis=at.uv > index.log
uvsplit vis=at.uv > split.log
# Flag the interval of unusable Y response on antenna 3 at 4.8 GHz.
for s in 2255-282.4800 pks2225-253.4800; do
  uvflag vis=$s flagval=flag 'select=ant(3),time(03jan25:23:30,03jan26:02:09)'
done
for f in 4800 8640; do
  a=1934-638.$f; b=2255-282.$f; t=pks2225-253.$f
  mfcal refant=2 vis=$a interval=1 'select=time(03jan25:22:25,03jan25:22:32)'
  gpcal refant=2 vis=$a interval=1 options=xyvary 'select=time(03jan25:22:25,03jan25:22:32)'
  gpcopy vis=$a out=$b
  gpcal refant=2 vis=$b interval=4 options=xyvary,qusolve,nopol
  gpplt vis=$b log=b3.$f
  gpboot vis=$b cal=$a 'select=time(03jan25:23:30,03jan26:09:35)'
  gpplt vis=$b log=a3.$f
  gpcopy vis=$b out=$t
  puthd in=$t/interval value=0.045
  uvaver vis=$t stokes=i out=final.$f
  fits op=uvout in=final.$f out=final.$f.fits
  invert vis=final.$f stokes=i options=mfs imsize=1024 cell=0.25 sup=0 map=dirty3.$f beam=beam3.$f
  fits in=dirty3.$f op=xyout out=dirty3.$f.fits
  {
    echo "Primary calibrator, selected scan"
    uvfit vis=$a object=point spar=3,0,0 'select=time(03jan25:22:25,03jan25:22:32)'
    echo "Secondary calibrator, later scans"
    uvfit vis=$b object=point spar=3,0,0 'select=time(03jan26:02:40,03jan26:09:35)'
    echo "Target"
    uvfit vis=final.$f object=point spar=0.001,-4,-23.6
    uvfit vis=final.$f object=gaussian spar=0.001,-4,-23.6,2,2,0
    for s in 'uvrange(0,45)' 'uvrange(45,180)' 'time(03jan25:22:00,03jan26:03:30)' 'time(03jan26:03:30,03jan26:10:00)' '-ant(6)'; do
      echo "$s"
      uvfit vis=final.$f object=point spar=0.001,-4,-23.6 select="$s"
    done
  } > "checks.$f.log"
done
for f in 4800 8640; do
  linmos in=dirty3.$f out=pb.$f
  fits in=pb.$f op=xyout out=pb.$f.fits
done
