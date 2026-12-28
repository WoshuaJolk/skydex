"""Step 1. Downloads the inputs, builds the orbit program and the planet tables. About a minute."""
import os, subprocess, sys, urllib.parse, urllib.request
HERE=os.path.dirname(os.path.abspath(__file__)); V='https://vizier.cfa.harvard.edu/viz-bin/asu-tsv?'
GET={'ast.json':'https://ssd-api.jpl.nasa.gov/sbdb_query.api?fields=spkid,full_name,H,diameter,albedo,epoch,e,a,i,om,w,ma,condition_code,class&full-prec=true&sb-kind=a&sb-cdata='+urllib.parse.quote('{"AND":["H|LT|13"]}'),
 'ubsc.tsv':V+'-source=J/AJ/164/36&-out.max=3000&-out=HIP,Hpmag,Bin,Source,RA_ICRS,DE_ICRS,plx,pmRA,pmDE,e_RA_ICRS,e_DE_ICRS,e_pmRA,e_pmDE,c12,c14,c15,c24,c25,c45',
 'hip2.tsv':V+'-source=I/311/hip2&-out=HIP,RArad,DErad,Plx,pmRA,pmDE,e_RArad,e_DErad,e_pmRA,e_pmDE,Hpmag,B-V&Hpmag=%3C4.7&-out.max=2000'}
for f,u in GET.items():
    if not os.path.exists(f): urllib.request.urlretrieve(u,f); print(f,os.path.getsize(f),'bytes')
if not os.path.exists('libocc.dylib'): subprocess.run(['cc','-O3','-ffast-math','-fno-finite-math-only','-shared','-fPIC','-pthread','-o','libocc.dylib',HERE+'/occ.c','-lm'],check=True)
if not os.path.exists('eph.bin'): subprocess.run([sys.executable,HERE+'/export_eph.py'],check=True,stdout=subprocess.DEVNULL)
print('ready')
