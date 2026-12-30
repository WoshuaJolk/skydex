"""Retrieve optical FITS cutouts in a new working directory. Run gaia.py too."""
from pathlib import Path
import requests
ra,dec=337.12940934,-25.13152569
for name,bands in [('ls-dr10','grz'),('ls-i','i')]+[('hips'+b,b) for b in 'grizy']:
    path=Path(name+'.fits')
    if path.exists():
        continue
    if name.startswith('ls'):
        url=f'https://www.legacysurvey.org/viewer/fits-cutout?ra={ra}&dec={dec}&layer=ls-dr10&pixscale=0.262&size=400&bands={bands}'
    else:
        url=f'https://alasky.cds.unistra.fr/hips-image-services/hips2fits?hips=CDS%2FP%2FPanSTARRS%2FDR1%2F{bands}&width=420&height=420&fov=0.032&projection=TAN&coordsys=icrs&ra={ra}&dec={dec}&format=fits'
    r=requests.get(url,timeout=120)
    r.raise_for_status()
    assert r.content.startswith(b'SIMPLE')
    path.write_bytes(r.content)
