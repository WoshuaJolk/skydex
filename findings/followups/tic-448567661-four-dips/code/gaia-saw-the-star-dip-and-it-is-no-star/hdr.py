"""Camera, chip, place on the chip and sky map of each cutout"""
import subprocess,zipfile,io,json
from astropy.io import fits
from concurrent.futures import ThreadPoolExecutor as T
def g(s):
    f=f'tc/h{s}.zip';subprocess.run(['curl','-sL','-m','100',f'https://mast.stsci.edu/tesscut/api/v0.1/astrocut?ra=211.595886&dec=-69.821012&y=13&x=13&units=px&sector={s}','-o',f]);z=zipfile.ZipFile(f);h=fits.open(io.BytesIO(z.read([n for n in z.namelist() if n.endswith('fits')][0])));H=h[2].header;K=h[1].header
    d={k:H[k] for k in H if k in('CRPIX1','CRPIX2','CRVAL1','CRVAL2','PC1_1','PC1_2','PC2_1','PC2_2','CDELT1','CDELT2','CTYPE1','CTYPE2','CD1_1','CD1_2','CD2_1','CD2_2')};d.update(cam=h[0].header['CAMERA'],ccd=h[0].header['CCD'],col=K['1CRV5P'],row=K['2CRV5P'],cols=h[1].columns.names,name=z.namelist()[0]);subprocess.run(['rm',f]);return s,d
if __name__=='__main__':
    R=dict(T(4).map(g,(39,65,101,102)));json.dump(R,open('hdr.json','w'));print(R)
