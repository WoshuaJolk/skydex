# Gaia per-visit tables and spectra (quad.py, ep.py, rv.py), then the TESS cutouts
mkdir -p ep sp tc; python3 rv.py $(cat ids.txt); python3 ep.py 3757675687659638656 6705395202714084096 2681760094811113856
bash get.sh $(cat ids.txt)
while read n ra de s; do (for k in 1 2 3; do curl -sL -m 100 "https://mast.stsci.edu/tesscut/api/v0.1/astrocut?ra=$ra&dec=$de&y=9&x=9&units=px&sector=$s" -o tc/$n.zip && python3 -I -m zipfile -e tc/$n.zip tc/$n 2>/dev/null && rm tc/$n.zip && break; done) & done <<L
55093314 161.650137 -11.159125 100
339908175 279.92551 -47.236126 104
405406938 329.100954 1.411139 82
L
wait
