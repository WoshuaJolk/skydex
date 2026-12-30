"""Summarize outputs of reduce2003.sh in the current directory."""
import re
from pathlib import Path
import numpy as np
from astropy.io import fits
from astropy.wcs import WCS
from scipy.ndimage import map_coordinates

for f in (4800,8640):
    logs=Path(f'checks.{f}.log').read_text()
    fits_uv=np.asarray(re.findall(r'Flux:\s+([\d.E+-]+)\s+\+/-\s+([\d.E+-]+)',logs),float)
    x,y=np.asarray(re.findall(r'Offset Position .*?:\s+([\d.-]+)\s+([\d.-]+)',logs),float)[2]
    image,h=fits.getdata(f'dirty3.{f}.fits',header=True)
    image=image.squeeze().astype(float)*1000
    corrected=fits.getdata(f'pb.{f}.fits').squeeze().astype(float)*1000
    w=WCS(h).celestial
    X,Y=w.wcs.crpix-1+np.array([x,y])/3600/w.wcs.cdelt
    factor=map_coordinates(corrected/image,[[Y],[X]],order=1)[0]
    print(f'{f} MHz',w.pixel_to_world(X,Y).to_string('hmsdms',precision=4))
    print('Primary and secondary in Jy',fits_uv[:2,0])
    print('Primary beam correction',round(factor,5))
    print('Dirty image MAD x 1.4826 in mJy/beam',round(np.median(abs(image-np.median(image)))*1.4826,4))
    for label,vals in zip(['Point','Gaussian','0-45 klambda','45-180 klambda','Earlier','Later','Omit CA06'],fits_uv[2:]):
        print(label, 'mJy, statistical errors only', *(vals*1000*factor).round(4))
