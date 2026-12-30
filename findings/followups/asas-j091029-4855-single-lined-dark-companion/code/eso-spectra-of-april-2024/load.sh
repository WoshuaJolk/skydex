# finished spectra from ESO, one at a time, 30 s apart, stops at the first refusal. Files land in data/. usage: sh load.sh
mkdir -p data; get() { [ -s data/$1.fits ] && return; c=$(curl -sSL -m 200 -o data/$1.part -w "%{http_code}" "https://dataportal.eso.org/dataPortal/file/$2"); [ "$c" = 200 ] || { echo "$1 answer $c: stop"; exit 1; }; mv data/$1.part data/$1.fits; sleep 30; }
get hd-uvb ADP.2023-09-15T11:25:23.528; get hd-vis ADP.2023-09-15T11:25:23.532
get tau2-uvb ADP.2025-03-17T18:58:58.551; get tau2-vis ADP.2025-03-17T18:58:58.555
get hd13-uvb ADP.2014-05-17T10:48:07.713; get hd13-vis ADP.2014-05-17T10:48:08.120
get hd15-uvb ADP.2014-05-17T11:57:36.433; get hd15-vis ADP.2014-05-17T11:57:36.403
get hd21-uvb ADP.2014-05-17T20:04:30.840; get hd21-vis ADP.2014-05-17T20:04:30.297
get star1-uvb ADP.2024-04-18T07:53:50.169; get star1-vis ADP.2024-04-18T07:53:50.173
get star2-vis ADP.2024-04-18T07:53:50.186; get star2-uvb ADP.2024-04-18T07:53:50.191
