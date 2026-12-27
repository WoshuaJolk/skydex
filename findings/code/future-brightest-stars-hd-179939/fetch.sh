#!/bin/sh
# Fetches the public star tables from the VizieR mirror at CfA, three at a time, and retries when a table comes back empty.
V=https://vizier.cfa.harvard.edu/viz-bin/asu-tsv
g() { for i in 1 2 3 4; do n=$(grep -c . "d/$1.tsv" 2>/dev/null || echo 0); [ "$n" -gt "$4" ] && return; curl -sG --max-time 60 "$V" -d "-source=$2" -d "-out.max=unlimited" -d "-out=$3" -o "d/$1.tsv"; done; }
mkdir -p d raw
g hip2 I/311/hip2 HIP,RArad,DErad,Plx,e_Plx,pmRA,e_pmRA,pmDE,e_pmDE 100000 &
g hip I/239/hip_main HIP,Vmag,B-V,SpType 100000 &
g xhip V/137D/XHIP HIP,RV,e_RV,q_RV,Comp 100000 &
wait
g gont III/252/table8 HIP,RV,e_RV 30000 &
g crv2 III/254/crvad2 HIP,Comp,RV,e_RV 50000 &
g hgca J/ApJS/254/42/catalog HIP,pmRAhg,pmDEhg,e_pmRAhg,e_pmDEhg,chi2 100000 &
wait
g bsc V/50/catalog HR,Name,HD,Vmag,B-V,SpType,RadVel 9000 &
g eks_all J/A+A/537/A146/tables Mini,Rot,Line,Time,logL,logTe 19000 &
g ids IV/27A/catalog HD,HIP,HR,Bayer,Cst,Fl 3000 &
wait
wc -l d/*.tsv
# the star models are kept in two files, without (n) and with (r) rotation
for r in n r; do { grep -v '^#' d/eks_all.tsv | grep . | head -3; grep -v '^#' d/eks_all.tsv | awk -F'\t' -v r=$r '$2==r'; } > d/eks_$r.tsv; done
