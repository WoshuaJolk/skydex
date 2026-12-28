# TESS images (15x15 pixels) of the five sectors, from TESScut at MAST
for s in 43 44 45 71 72; do curl -sL -o cut$s.zip "https://mast.stsci.edu/tesscut/api/v0.1/astrocut?ra=92.354113&dec=22.401849&y=15&x=15&sector=$s"; python3 -m zipfile -e cut$s.zip c$s; done
