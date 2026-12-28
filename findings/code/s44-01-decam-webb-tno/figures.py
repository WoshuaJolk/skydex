"""Render measured DECam stamps on a fixed sky grid within each night."""
from pathlib import Path
import numpy as np,pandas as pd,json
from astropy.io import fits
from astropy.wcs import WCS
from scipy.ndimage import map_coordinates
from scipy.interpolate import RectBivariateSpline
from PIL import Image,ImageDraw,ImageFont
base=Path(__file__).resolve().parent
def font(size):return ImageFont.truetype('DejaVuSans.ttf',size)
def maps(d,stamps,cache,size=410,fov=15.):
    c=d[['ra','dec']].mean().values
    f=np.array([-1/np.cos(np.deg2rad(c[1])),-1])/3600.
    output=[]
    for r in d.itertuples():
        key=r.key+'-'+str(r.hdu)
        w=WCS(fits.getheader(cache/(key+'.fits'),1))
        yy,xx=np.mgrid[0:size:21j,0:size:21j]
        pix=w.all_world2pix(c+(np.c_[xx.ravel(),yy.ravel()]-(size-1)/2)*(fov/size)*f,0)
        loc=np.stack([RectBivariateSpline(yy[:,0],xx[0],v.reshape(xx.shape))(np.arange(size),np.arange(size)) for v in pix.T])
        stamp=stamps/r.source/(key+'.npz')
        t=np.load(stamp)['stamps']
        a=json.loads(stamp.with_suffix('.json').read_text())
        u=loc-np.array([a['x'],a['y']])[:,None,None]+46
        dif,sci,ref=[map_coordinates(m,u[::-1],order=3) for m in t]
        cx,cy=(np.array([r.ra,r.dec])-c)/f*size/fov+(size-1)/2
        output.append((r.key,(cx,cy),(dif-a['med'])/a['sd'],sci/a['sci_sig'],ref/a['ref_sig']))
    return output
def tone(z,difference=True):
    values=np.array([-5.,-2.,-.5,0.,1.35,3.,6.5,12.,60.])
    palette=np.array([[127,69,44],[46,32,37],[11,19,31],[12,21,31],[41,62,79],[93,152,178],[223,238,237],[255,249,224],[255,255,255]])
    if not difference:
        values=np.array([-1.,0.,.5,1.5,3.,6.,13.,38.,90.])
        palette=np.array([[2,4,9],[8,15,28],[20,30,45],[56,76,91],[105,133,147],[158,174,177],[220,219,204],[247,230,200],[255,255,252]])
    return Image.fromarray(np.uint8(np.stack([np.interp(z,values,col) for col in palette.T],axis=2)))
def annotate(pic,xy,radius,text=None):
    layer=ImageDraw.Draw(pic)
    x,y=xy
    for sign in [-1,1]:
        t=sign*radius
        layer.line((x+t,y,x+1.54*t,y),'#ffb256',3)
    if text:layer.text((16,13),text,font=font(16),fill='#fff6de',stroke_width=2,stroke_fill='#080d14')
    return pic
def make(stamps,cache,folder):
    tab=pd.read_csv(base/'astrometry.csv')
    p=tab[tab.date=='2025-06-27']
    seq=maps(p,stamps,cache,518,15.)
    for style in [0,1]:
        frames=[annotate(tone(a[2+style],style==0),a[1],47,a[0][11:13]+'∶'+a[0][13:15]+' UTC') for a in seq]
        frames[0].save(folder/('motion'+str(style)+'.webp'),save_all=True,append_images=frames[1:],duration=880,loop=0,method=6,quality=90)
    days=['2024-06-02','2024-06-08','2024-07-08','2025-06-21','2025-06-27','2025-06-30']
    canvas=Image.new('RGB',(900,724),'#080f19');layer=ImageDraw.Draw(canvas)
    layer.text((21,13),'One moving source across two observing seasons',font=font(30),fill='#fff7df')
    layer.text((23,55),'DECam   /   r band     •     Difference images centered on the tested positions',font=font(20),fill='#9cbacf')
    for i,k in enumerate(days):
        r=tab[tab.date==k].sort_values('snr').tail(1).copy()
        r['ra']=r.pra;r['dec']=r.pde
        a=maps(r,stamps,cache,282,15.)[0]
        img=tone(a[2]);annotate(img,a[1],28,k.replace('-',' · '))
        canvas.paste(img,(16+293*(i%3),98+295*(i//3)))
    layer.text((19,688),'Each field spans 15″      •      North up, east left      •      Orange marks the tested position',font=font(18),fill='#c1d4dd')
    canvas.save(folder/'seasons.webp',method=6,quality=86)
if __name__=='__main__':
    import sys
    make(*map(Path,sys.argv[1:]))
