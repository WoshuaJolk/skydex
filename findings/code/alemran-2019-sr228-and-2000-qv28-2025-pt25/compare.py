"""Check the same sky positions on a different date. Fit March trail lengths and position angles."""
from measure import *
def main():
 ss=rows('image-inputs.csv')
 byfile={r['file']:r for r in ss}
 results=[];plots={}
 for link in rows('comparison-inputs.csv'):
  comp=byfile[link['template']]
  with fits.open(cache/link['file']) as h:
   a=h[1];assert a.header['CCDNUM']==int(link['hdu'])
   im=a.data.astype(float);w=WCS(a.header);s=a.header['FWHM']/2.355
   for row in ss:
    if not row['file'].startswith(link['sci']):continue
    p=w.all_world2pix([[float(row['ra']),float(row['dec'])]],0)[0]
    M=matrix(w,p);inv=np.linalg.inv(M)
    out=dict(file=row['file'],other=link['template'],filter=comp['band'],seconds=comp['seconds'],edge_px=round(inframe(p,im),1))
    if inframe(p,im)>20:
     delta,count,sd=register({**row,'mjd':comp['mjd']},w,p,im,s,M)
     p+=delta
     v=score(im,p,s,np.zeros(2),inv)
     out.update(n_ref=count,forced=round(v[0],3),higher=(v[1:]>=v[0]).sum(),controls=np.isfinite(v[1:]).sum())
     y,x=np.mgrid[8:-8.01:-.125,8:-8.01:-.125]
     xpix,ypix=np.einsum('ij,jkl->ikl',inv,np.array([x,y]))
     z=map_coordinates(im,[p[1]+ypix,p[0]+xpix],order=1,cval=np.nan)
     plots[row['file']+'_'+comp['file']]=(z-np.nanmedian(z))/mad(z)
    results.append(out)
 save('comparison.csv',results)
 if '--plots' in sys.argv:np.savez('comparisons.npz',**plots)
 tracks=[]
 for r in ss:
  if not r['file'].startswith('2403'):continue
  with fits.open(cache/('d'+r['file']+'.fits')) as h:
   im=h[1].data.astype(float); w=WCS(h[1].header)
   p=w.all_world2pix([[float(r['ra']),float(r['dec'])]],0)[0]
   M=matrix(w,p);inv=np.linalg.inv(M);s=h[1].header['FWHM']/2.355
   p+=register(r,w,p,im,s,M)[0]
   j,i=np.rint(p).astype(int)
   y,x=np.mgrid[-18:19,-18:19];a=im[i+y,j+x]
   x=x+j-p[0];y=y+i-p[1];a-=np.median(a)
   prior=np.array([float(r['trail_east']),float(r['trail_north'])])
   def residual(v):
    z=template(x-v[0],y-v[1],v[2],v[3:]); h=np.sum(z*a)/np.sum(z*z)
    return (a-h*z).ravel()
   # Multi-start line fit. The image alone has a 180 degree ambiguity.
   solutions=[least_squares(residual,[0,0,s,8*np.cos(u),8*np.sin(u)],bounds=([-5,-5,s*.6,-28,-28],[5,5,1.6*s,28,28])) for u in np.arange(6)*np.pi/6]
   v=min(solutions,key=lambda r:r.cost).x
   best=M@v[3:]
   pa=lambda x:np.rad2deg(np.arctan2(x[0],x[1]))%180
   tracks.append(dict(file=r['file'],pred_arcsec=round(np.linalg.norm(prior),3),fit_arcsec=round(np.linalg.norm(best),3),pred_angle=round(pa(prior),2),fit_angle=round(pa(best),2)))
 save('trails.csv',tracks)
if __name__=='__main__':main()
