"""Optional comparison with Pan-STARRS stacks. Different bands, seeing and depths."""
import requests,pandas as pd,numpy as np
from pathlib import Path
Path('other17').mkdir(exist_ok=True)
for band in 'yz':
 path=Path('other17',band+'0')
 if not path.exists():
    uri=f'https://ps1images.stsci.edu/rings.v3.skycell/0770/025/rings.v3.skycell.0770.025.stk.{band}.unconv.fits'
    r=requests.get(uri,timeout=120);r.raise_for_status();path.write_bytes(r.content)
from astropy.io import fits
from astropy.wcs import WCS
from pathlib import Path
import numpy as np,pandas as pd
import warnings
warnings.simplefilter('ignore')
q=pd.read_csv('data17.csv')
from scipy.ndimage import gaussian_filter,map_coordinates
for k in 'yz':
 p=Path('other17')/(k+'0')
 if not p.exists():continue
 with fits.open(p) as h:
    w=WCS(h[1].header);xy=w.all_world2pix([[q.pra.mean(),q.pde.mean()]],0)[0]
    x,y=np.rint(xy).astype(int)-160;f=h[1].data[y:y+320,x:x+320].astype(float)
    f-=np.nanmedian(f);f=gaussian_filter(np.nan_to_num(f),1.8)-gaussian_filter(np.nan_to_num(f),6.0)
    f/=np.nanmedian(abs(f))*1.482602
    print(k,xy,map_coordinates(f,(xy-[x,y])[::-1,None],order=1),f[158:163,158:163].max(),flush=True)
