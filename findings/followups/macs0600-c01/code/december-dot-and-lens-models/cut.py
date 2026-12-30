"""cut.py: pieces of the public Webb mosaics around the arc (Amazon's copy of MAST, only the rows needed). x from -22 to +34 arcsec (west), y from -72 to -30 arcsec, from the model's middle. data/BAND_DAY.npy (nJy per pixel) and .hdr"""
import urllib.request,numpy as np,sys,os,time,math; from astropy.io import fits; from astropy.wcs import WCS
S='https://stpubdata.s3.amazonaws.com/jwst/public/'; H={'User-Agent':'research-client/1.0'}; C0=(90.0340448,-20.1358); X=(-22,34); Y=(-72,-30)
E=[('jw06882-o024_t024','2025-11',('f200w','f115w','f150w','f210m','f277w','f300m','f356w','f410m','f444w','f090w')),('jw06796-o010_t001','2026-01',('f200w','f115w','f150w','f277w','f356w','f410m','f444w','f090w')),('jw06882-o062_t024','2026-12',('f210m','f300m')),('jw04573-o001_t001','2024-01',('f200w','f115w','f090w'))]
def get(k,a,b):
    for i in range(5):
        try: return urllib.request.urlopen(urllib.request.Request(S+k,headers={**H,'Range':f'bytes={a}-{b-1}'}),timeout=120).read()
        except Exception as e:
            if '404' in str(e) or '403' in str(e): raise
            time.sleep(5)
    raise SystemExit('no answer')
def head(k,o):
    d=b''
    while True:
        d+=get(k,o+len(d),o+len(d)+57600)
        for j in range(0,len(d)-2879,2880):
            if any(d[j+c:j+c+80].startswith(b'END     ') for c in range(0,2880,80)): return fits.Header.fromstring(d[:j+2880].decode('latin1')),o+j+2880
if __name__=='__main__':
    os.makedirs('data',exist_ok=True)
    for root,day,B in E:
        for b in B:
            p=f'data/{b}_{day}.npy'
            if os.path.exists(p): continue
            k=f"{root[:7]}/L3/t/{root[8:12]}/{root}_nircam_clear-{b}_i2d.fits"; h0,o=head(k,0); h,o=head(k,o); nx,ny=h['NAXIS1'],h['NAXIS2']; w=WCS(h); cd=math.cos(math.radians(C0[1]))
            c=np.array([w.all_world2pix(C0[0]-x/3600/cd,C0[1]+y/3600,0) for x in X for y in Y]); x0,x1=int(max(0,c[:,0].min())),int(min(nx,c[:,0].max())); y0,y1=int(max(0,c[:,1].min())),int(min(ny,c[:,1].max()))
            if x1<=x0 or y1<=y0: print(b,day,'outside',flush=True); continue
            buf=b''.join(get(k,o+a*nx*4,o+min(a+800,y1)*nx*4) for a in range(y0,y1,800)); d=np.frombuffer(buf,'>f4').reshape(y1-y0,nx)[:,x0:x1]*h['PIXAR_SR']*1e15
            np.save(p,d.astype('f4')); h['CRPIX1']-=x0; h['CRPIX2']-=y0; h['NAXIS1']=x1-x0; h['NAXIS2']=y1-y0; h.totextfile(p[:-3]+'hdr',overwrite=True); print(b,day,d.shape,round(h['PIXAR_A2']**.5,4),h0.get('DATE-OBS'),h0.get('EFFEXPTM'),'bad',round(float(np.mean((d==0)|~np.isfinite(d))),2),flush=True)
