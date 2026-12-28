#!/bin/sh
# Fetches the public tables that the scripts need, from the VizieR mirror at CfA.
V=https://vizier.cfa.harvard.edu/viz-bin/asu-tsv
g() { curl -sG --max-time 280 "$V" -d "-source=$2" -d "-out.max=unlimited" -d "-out=$3" $4 -o "d/$1.tsv"; }
mkdir -p d raw
g hipm I/239/hip_main HIP,Vmag,B-V,SpType "--data-urlencode Vmag=<8.5 --data-urlencode Plx=>0.7" &
g crv2 III/254/crvad2 HIP,HD,Comp,RV,e_RV,SpType,Vmag,Bmag "--data-urlencode Plx=>0.7 --data-urlencode HIP=>0" &
g bsc V/50 HR,Name,HD,Vmag,B-V,SpType,RadVel "" &
g gont III/252/table8 HIP,RV,e_RV "" &
g hgca J/ApJS/254/42/catalog HIP,pmRAhg,pmDEhg,e_pmRAhg,e_pmDEhg,chi2 "" &
g eks J/A+A/537/A146/tables Mini,Rot,Line,Time,logL,logTe "--data-urlencode Mini=>3.9" &
wait
wc -l d/*.tsv
