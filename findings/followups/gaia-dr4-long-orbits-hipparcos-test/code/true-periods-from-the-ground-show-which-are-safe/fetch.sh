#!/bin/sh
# tables of the entry, SB9, ORB6, planets, Feng et al. 2022, and all bright Gaia DR4 astrometric orbits above 300 days
set -e
B=https://raw.githubusercontent.com/WoshuaJolk/skydex/main/findings/code/gaia-dr4-long-orbits-hipparcos-test
for f in orbits.csv joint_fit_hipparcos.csv; do curl -sf $B/$f -o $f; done
V=https://vizier.cfa.harvard.edu/viz-bin/asu-tsv
curl -s "$V?-source=B/sb9/main&-out.max=10000&-out=Seq,RAJ2000,DEJ2000,_RAJ2000,_DEJ2000,mag1,Sp1&-oc.form=d" | grep -v "^#" | grep . > sb9m.tsv
curl -s "$V?-source=B/sb9/orbits&-out.max=20000&-out=**" | grep -v "^#" | grep . > sb9o.tsv
curl -s "http://www.astro.gsu.edu/wds/orb6/orb6orbits.txt" -o orb6.txt
curl -s "$V?-source=J/ApJS/262/21&-out.max=500&-out=Companion,Host,Per-d,e_Per-d&-out.add=_RAJ,_DEJ" | grep -v "^#" | grep . > feng.tsv
curl -s -G "https://exoplanetarchive.ipac.caltech.edu/TAP/sync" --data-urlencode "format=csv" --data-urlencode "query=select pl_name,ra,dec,pl_orbper,pl_orbpererr1,pl_orbeccen,pl_bmassj,discoverymethod from pscomppars where pl_orbper>300 and pl_bmassj>2" > nea.csv
python3 pos.py
i=0
for r in "0 AND 8.4999999" "8.5 AND 9.2999999" "9.3 AND 9.8999999" "9.9 AND 10.3999999" "10.4 AND 10.7999999"; do i=$((i+1)); python3 tap.py all_$i.csv "SELECT n.source_id,n.solution_type,n.period,n.period_error,n.eccentricity,n.significance,g.ra,g.dec,g.pmra,g.pmdec,g.phot_g_mean_mag FROM gaiadr4.nss_two_body_orbit AS n JOIN gaiadr4.gaia_source AS g USING (source_id) WHERE n.period>300 AND n.solution_type IN ('Orbital','OrbitalAlternative','OrbitalPoorlyConstrained','AstroSpectroSB1','AstroSpectroSB2') AND g.phot_g_mean_mag BETWEEN $r"; done
