# stars of similar brightness close to the target, and their ASAS-SN light curves
curl -s -m 40 "https://irsa.ipac.caltech.edu/cgi-bin/Gator/nph-query?catalog=gaia_dr3_source&spatial=cone&radius=1500&radunits=arcsec&objstr=354.100425+-48.834209&outfmt=1&selcols=source_id,phot_g_mean_mag,bp_rp&constraints=phot_g_mean_mag+between+12.9+and+13.8" | grep -v '^[\\|]' | grep -v 6523430323281262208 > near.txt
k=0; while read ra dec a b id g c rest; do k=$((k+1)); [ $k -gt 3 ] && break
 i=$(curl -s -m 25 "https://asassn-v3.ifa.hawaii.edu/v3/stars/cone?ra=$ra&dec=$dec&r=10" | grep -o '"star_id":[0-9]*' | head -1 | cut -d: -f2); echo "$k $ra $dec $a $b $id $g star $i"; sleep 2
 [ -n "$i" ] && curl -s -m 60 "https://asassn-v3.ifa.hawaii.edu/v3/stars/$i/lc?format=csv" -o n$k.csv; sleep 2; done < near.txt
