import requests,zipfile,io
from concurrent.futures import ThreadPoolExecutor
def cut(s):
    r=requests.get('https://mast.stsci.edu/tesscut/api/v0.1/astrocut',params=dict(ra=319.189064,dec=-25.787227,y=13,x=13,units='px',sector=s),timeout=100); z=zipfile.ZipFile(io.BytesIO(r.content)); open(f'tc/{s}.fits','wb').write(z.read(z.namelist()[0])); return s
with ThreadPoolExecutor(5) as p: print(list(p.map(cut,(28,68,92,95))))
