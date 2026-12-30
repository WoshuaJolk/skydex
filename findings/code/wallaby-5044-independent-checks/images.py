"""Use only registered Legacy Viewer FITS images. Linear combinations for colour, asinh stretch."""
from pathlib import Path
import numpy as np
from astropy.io import fits
from PIL import Image
from scipy.ndimage import gaussian_filter
def stretch(channels,gain,high):
    x=np.maximum(np.array(channels),0)
    l=np.maximum(x.mean(axis=0),1e-8)
    rgb=np.nan_to_num(x/l*(np.arcsinh(gain*l)/np.arcsinh(gain*high))).clip(0,1)
    return Image.fromarray(np.uint8(np.round(255*rgb.transpose(1,2,0)[::-1]))).resize((600,600),Image.Resampling.LANCZOS)
def build(raw,assets):
    assets.mkdir(parents=True,exist_ok=True)
    x=fits.getdata(raw/'blue.fits').astype(float)
    g,r,i,z=x
    color=stretch([i*.6,r*.815,g*1.67],19,.725)
    n,f=fits.getdata(raw/'galex.fits').astype(float)
    n,f=gaussian_filter(n,.85),gaussian_filter(f,.85)
    uv=stretch([.45*n,.80*n+1.1*f,.55*n+4.1*f],27,.086)
    a,b=fits.getdata(raw/'wise.fits').astype(float)
    ir=stretch([b*1.24,.5*(a+b),a*.80],.01,1450)
    for name,im in zip(['visible','uv','ir'],[color,uv,ir]):
        im.save(assets/(name+'.webp'),quality=90,method=6)
