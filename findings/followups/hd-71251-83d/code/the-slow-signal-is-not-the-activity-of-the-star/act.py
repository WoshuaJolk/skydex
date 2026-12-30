# activity of the star from the public spectra: calcium H and K (S index), H-alpha, sodium; star at rest with the header speed
import glob,json,csv,numpy as np
from astropy.io import fits
from multiprocessing import Pool
C=299792.458; SP={'ADP.'+r['file'][4:].replace(':','_') if 0 else r['file'].replace(':','_'):r for r in csv.DictReader(open('e/spectra.csv'))}
def one(f):
    k=f.split('/')[-1][:-5]; h=fits.open(f); d=h[1].data; w=d['WAVE_AIR'][0].astype(float); y=d['FLUX'][0].astype(float); e=d['ERR'][0].astype(float); q=d['QUAL'][0]; H=h[0].header; v=H['HIERARCH ESO QC CCF RV'] if 'ESO QC CCF RV' in H else -32.5
    w=w/(1+v/C); dw=np.gradient(w); ok=np.isfinite(y)&np.isfinite(e)&(e>0)
    def band(c,b,tri=False):
        t=np.clip(1-abs(w-c)/b,0,None) if tri else (abs(w-c)<b/2)*1.; t=t*dw*ok; s=t.sum(); return (t*np.where(ok,y,0)).sum()/s,np.sqrt(((t*np.where(ok,e,0))**2).sum())/s
    o=dict(file=k,bjd=H['HIERARCH ESO QC BJD'],snr=H.get('SNR',0),v=v)
    K,HH,V,R=band(3933.664,1.09,1),band(3968.47,1.09,1),band(3901.07,20),band(4001.07,20); den=V[0]+R[0]; s=(K[0]+HH[0])/den; o['S']=s; o['eS']=np.hypot(K[1],HH[1])/den; o['K']=K[0]/den; o['H']=HH[0]/den; o['vr']=V[0]/R[0]; o['fR']=R[0]/band(5500,40)[0]; o['blue']=R[0]
    for n,b in(('Ha',.6),('Ha16',1.6)): a,l,r=band(6562.808,b),band(6550.87,10.75),band(6580.31,8.75); o[n]=a[0]/(l[0]+r[0]); o['e'+n]=a[1]/(l[0]+r[0])
    a,b_=band(5895.92,.5),band(5889.95,.5); l,r=band(5805,10),band(6090,20); o['Na']=(a[0]+b_[0])/(l[0]+r[0])
    a=band(5875.62,.4); o['He']=a[0]/(band(5869,5)[0]+band(5881,5)[0]); return o
if __name__=='__main__':
    with Pool(8) as p: T=p.map(one,sorted(glob.glob('sp/ADP.2026*.fits')))
    T.sort(key=lambda r:r['bjd']); json.dump(T,open('act.json','w'),default=float); print(len(T),'spectra')
    yr=np.array([2000+(r['bjd']-2451544.5)/365.25 for r in T])
    for n in('S','Ha','Ha16','Na','He'):
        z=np.array([r[n] for r in T]); print(n,'median %.4f scatter %.4f'%(np.median(z),1.4826*np.median(abs(z-np.median(z)))),'yearly:',' '.join('%d:%.3f(%d)'%(a,np.median(z[yr.astype(int)==a]),(yr.astype(int)==a).sum()) for a in np.unique(yr.astype(int))))
    print('error of S: median %.4f'%np.median([r['eS'] for r in T]))
