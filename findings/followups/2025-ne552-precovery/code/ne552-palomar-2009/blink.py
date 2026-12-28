"""Blink two measured Palomar images on one sky grid. The brackets do not move."""
import numpy as np, pandas as pd
from PIL import Image, ImageDraw, ImageFont
from scipy.ndimage import gaussian_filter,map_coordinates
from pathlib import Path
import sys
from astropy.time import Time
q=pd.read_csv('ptf_target.csv').query("date=='2009-07-22'").reset_index(drop=True)
ra,de=q.pra.mean(),q.pde.mean()
scale=np.cos(np.deg2rad(de))
if '--extract' in sys.argv:
    from astropy.io import fits
    from astropy.wcs import WCS
    stars=pd.read_csv('ptf_stars.csv')
    y,x=np.mgrid[-50:51,-50:51]
    for i,r in q.iterrows():
        im,h=fits.getdata(str(r.expid)+'.fits',header=True)
        e,n=stars.loc[stars.frame==i,['east','north']].median()
        X,Y=WCS(h).all_world2pix(ra+(e-x)/3600/scale,de+(n-y)/3600,0)
        a,b=int(round(X[50,50])),int(round(Y[50,50]))
        blob=im[b-64:b+65,a-64:a+65].astype(float)
        med=np.median(blob);sigma=1.4826*np.median(abs(blob-med))
        img=map_coordinates(gaussian_filter((blob-med)/sigma,.76),[Y-b+64,X-a+64],order=3)
        np.savetxt('july%d.csv'%i,img,delimiter=',',fmt='%.5g')
def font(size):
    return ImageFont.truetype('DejaVuSans-Bold.ttf',size)
def frame(i,r,fov=48):
    field=np.loadtxt('july%d.csv'%i,delimiter=',')
    n=720
    v=(np.arange(n)-(n-1)/2)*fov/n
    a=map_coordinates(field,np.meshgrid(v+50,v+50,indexing='ij'),order=3)
    lut=np.array([[3,7,16],[7,18,36],[18,48,79],[55,123,152],[155,226,228],[252,249,215],[255,242,204]])
    marks=[-.63,-.17,.23,.74,1.3,2.5,9]
    im=Image.fromarray(np.stack([np.interp(a,marks,y) for y in lut.T],-1).astype('uint8'))
    draw=ImageDraw.Draw(im)
    rad=4.35*n/fov
    for angle in (0,90,180,270):
        for width,col in [(5,'#07101b'),(3,'#ffc577')]:
            draw.arc((360-rad,360-rad,360+rad,360+rad),angle-18,angle+18,fill=col,width=width)
    def label(x,y,s,size):
        draw.text((x,y),s,font=font(size),fill='#f3f7f8',anchor='lm',stroke_width=3,stroke_fill='#06101b')
    label(27,39,'PTF   /   22 July 2009',22)
    label(27,680,Time(r.mjd,format='mjd').isot[11:16]+' UTC',22)
    w=int(n*5/fov)
    draw.line([683-w,683,683,683],fill='#051325',width=7)
    draw.line([683-w,683,683,683],fill='#fff7dd',width=3)
    label(663-w/2,660,'5″',19)
    return im
if __name__=='__main__':
    frames=[frame(i,r) for i,r in q.iterrows()]
    frames[0].save('palomar.webp',save_all=True,append_images=frames[1:],duration=[1150,1150],loop=0,quality=82,method=6)
