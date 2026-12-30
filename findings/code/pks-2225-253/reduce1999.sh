set -e
atlod in="../Verified/*C810" out=all.uv options=birdie,rfiflag,xycorr,noauto
for day in 28 29; do
 mkdir -p d$day
 cd d$day
 uvsplit vis=../all.uv "select=source(1934-638,2245-328,tgs119z122),time(99jul$day:00:00:00,99jul$day:23:59:59)"
 for f in 1352 1416; do
  a=1934-638.$f; b=2245-328.$f; t=tgs119z122.$f
  mfcal vis=$a interval=1
  gpcal vis=$a interval=1 options=xyvary
  gpcopy vis=$a out=$b
  gpcal vis=$b interval=3 options=xyvary,nopol,qusolve
  gpboot vis=$b cal=$a
  gpcopy vis=$b out=$t
  puthd in=$t/interval value=0.04
  uvaver vis=$t stokes=i out=i.$f
  fits op=uvout in=i.$f out=i.$f.fits
  uvfit vis=i.$f object=point spar=0.008,0.35,-1.06
 done
 cd ..
done
