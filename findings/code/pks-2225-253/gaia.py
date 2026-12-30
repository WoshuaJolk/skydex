import requests
r=requests.get('https://vizier.cfa.harvard.edu/viz-bin/asu-tsv',params={'-source':'I/355/gaiadr3','-c':'337.129409 -25.131526','-c.rm':'3','-out':'RA_ICRS,DE_ICRS,pmRA,pmDE,Gmag,RUWE,Plx'},timeout=25);open('gaia','w').write(r.text)
