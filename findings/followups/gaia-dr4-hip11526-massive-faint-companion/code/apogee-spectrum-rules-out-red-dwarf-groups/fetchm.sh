# Six real red dwarfs (APOGEE DR17) for hreal.py
mkdir -p sp/m
f(){ curl -sfL -m 60 -o sp/m/$1_$3.fits "https://data.sdss.org/sas/dr17/apogee/spectro/aspcap/dr17/synspec_rev1/apo25m/$2/aspcapStar-dr17-$3.fits"; }
f 3500 120%2B08 2M00131578+6919372; f 3500 120-12 2M00383388+5127579; f 3500 120-45 2M00380386+1656028
f 3350 120-08 2M00391896+5508132; f 3350 119-48_MGA 2M00415543+1341162; f 3350 150-04 2M03431519+5006558
