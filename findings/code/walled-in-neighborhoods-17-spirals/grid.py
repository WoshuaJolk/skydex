"""grid.py GALAXY...: loads one galaxy's Webb pictures (7.7, 10, 11.3, 21 and 3.6 micrometers), brings them to one sharpness (0.9 arcsec) and one grid (0.333 arcsec), keeps the small maps in maps/, deletes the big files. One file at a time, stops at 403 or 429."""
import sys,os,json,time,shutil,urllib.request,urllib.error,urllib.parse,numpy as np
from astropy.io import fits; from astropy.wcs import WCS; from scipy.ndimage import gaussian_filter,map_coordinates
FW=dict(F770W=.269,F1000W=.328,F1130W=.375,F2100W=.674,F360M=.12); SHARP=.9; BANDS=['F2100W','F770W','F1000W','F1130W','F360M']
def get(uri,p):
    if os.path.exists(p): return
    if os.path.exists('STOP'): sys.exit('STOP stands')
    if shutil.disk_usage('.').free<15e9: sys.exit('disk')
    for k in range(4):
        try:
            with urllib.request.urlopen(urllib.request.Request('https://mast.stsci.edu/api/v0.1/Download/file?uri='+urllib.parse.quote(uri,safe=':/'),headers={'User-Agent':'catalog-check/1.0'}),timeout=120) as r,open(p+'.part','wb') as f:
                n=int(r.headers.get('Content-Length',0)); m=0
                while (b:=r.read(1<<20)): f.write(b); m+=len(b)
            if n and m!=n: raise OSError('short')
            os.rename(p+'.part',p); time.sleep(3); return
        except urllib.error.HTTPError as e:
            if e.code in(401,403,429): open('STOP','w').write('%s %s'%(e.code,uri))
            sys.exit('refused %d'%e.code)
        except OSError as e: print('dropped',e,flush=True); time.sleep(60)
    sys.exit('four drops')
def smooth(p,fw):
    """picture brought to SHARP, by strips of rows to spare memory"""
    with fits.open(p,memmap=True) as h:
        s=h['SCI']; w=WCS(s.header).celestial; px=float(np.mean(np.abs(np.diag(w.pixel_scale_matrix))))*3600; sg=np.sqrt(SHARP**2-fw**2)/2.3548/px; ny,nx=s.shape; bin=max(1,int(round(.111/px))); o=[]; pad=int(5*sg/bin+2)*bin; step=600//bin*bin
        for a in range(0,ny,step):
            lo,hi=max(0,a-pad),min(ny,a+step+pad); d=np.array(s.data[lo:hi],'f4'); bad=~np.isfinite(d)|(d==0); d[bad]=0; W=gaussian_filter((~bad).astype('f4'),sg,mode='constant'); G=gaussian_filter(d,sg,mode='constant'); G=np.where(W>.6,G/np.maximum(W,.01),np.nan); G[bad]=np.nan; o.append(G[a-lo:min(ny,a+step)-lo].astype('f4'))
    return np.vstack(o),w,px
if __name__=='__main__':
    os.makedirs('raw',exist_ok=True); os.makedirs('maps',exist_ok=True); U={(r['target_name'].replace(' ','').lower(),r['filters']):r['dataURL'] for r in json.load(open('phangs.json'))}
    for g in sys.argv[1:]:
        if os.path.exists(f'maps/{g}.npz'): continue
        t0=time.time(); M={}
        for b in BANDS:
            p=f'raw/{g}_{b.lower()}.fits'; get(U[g,b],p); im,w,px=smooth(p,FW[b])
            if b=='F2100W': W0=w; n=int(round(.333/px)); ny,nx=[k//n for k in im.shape]; Y,X=np.mgrid[:ny,:nx]*1.; ra,de=w.wcs_pix2world(X*n+(n-1)/2,Y*n+(n-1)/2,0); step=n*px
            x,y=w.wcs_world2pix(ra,de,0); ok=np.isfinite(im); v=map_coordinates(np.where(ok,im,0),[y,x],order=1,cval=0); k=map_coordinates(ok.astype('f4'),[y,x],order=1,cval=0); M[b]=np.where(k>.999,v,np.nan).astype('f4'); del im
            if g!='ic5332': os.remove(p)
        np.savez_compressed(f'maps/{g}.part.npz',**M,ra=ra.astype('f8'),dec=de.astype('f8'),step=step); os.rename(f'maps/{g}.part.npz',f'maps/{g}.npz'); print(g,M['F2100W'].shape,'step %.3f'%step,'pixels with all bands',int(np.all([np.isfinite(M[b]) for b in BANDS],0).sum()),'%.0f s'%(time.time()-t0),flush=True)
