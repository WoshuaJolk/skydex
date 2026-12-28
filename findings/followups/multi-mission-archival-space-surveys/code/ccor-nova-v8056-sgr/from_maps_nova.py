"""For reference: how fluxes.csv and cutouts.csv were measured on the daily median maps (data/st/<camera>_<day>.npz: m = map, c = pictures per pixel, ix0 and iy0 = first pixel, sunlon = longitude of the Sun; 20 arcsec pixels in ecliptic coordinates). The maps (some GB) are not attached; README.md says how they were made."""
import glob,csv,numpy as np,warnings; warnings.filterwarnings('ignore'); from scipy.spatial import cKDTree; from astropy.coordinates import SkyCoord
PX=20/3600.; O='out/'; import os; os.makedirs(O,exist_ok=True)
G=np.load('data/gaia/all.npz'); e=SkyCoord(268.57850,-27.60994,unit='deg').transform_to('barycentricmeanecliptic'); lo,la=e.lon.deg,e.lat.deg; T=cKDTree(np.c_[G['lon'],G['lat']]); g,h=np.mgrid[-10:11,-10:11]; W=csv.writer(open(O+'fluxes.csv','w')); W.writerow('camera date star ra_deg dec_deg gaia_v bp_rp flux pictures deg_from_sun'.split()); n=0
k=np.where((np.hypot(G['lon']-lo,G['lat']-la)<2.5)&(G['v']>7)&(G['v']<9.6)&(G['c']<1.9))[0]; I=[i for i in k if sum(10**(-.4*(G['v'][j]-G['v'][i])) for j in T.query_ball_point((G['lon'][i],G['lat'][i]),7*PX) if j!=i)<.05]
for cam in('c1','c2'):
    for f in sorted(glob.glob(f'data/st/{cam}_202[56]12*[0-9].npz')):
        d=f[-12:-4]
        if (cam,d)==('c1','20261222'): continue      # the camera pointed elsewhere for part of that day
        z=np.load(f); m=z['m']; c=z['c']; s=float(np.median(z['sunlon'])); rows=[]
        for q,i in enumerate([-1]+I):
            X,Y=(lo,la) if i<0 else (G['lon'][i],G['lat'][i]); x=X/PX-.5-int(z['ix0']); y=Y/PX-.5-int(z['iy0']); xi,yi=int(round(x)),int(round(y))
            if not(11<=xi<m.shape[1]-11 and 11<=yi<m.shape[0]-11): continue
            b=m[yi-10:yi+11,xi-10:xi+11].astype(float); r=np.hypot(g-(y-yi),h-(x-xi)); ap=r<=3.5; ri=(r>6)&(r<9.5)
            if not np.isfinite(b[ap]).all() or np.isfinite(b[ri]).sum()<60 or c[yi,xi]<max(8,.15*c.max()): continue
            rows.append((cam.replace('c','CCOR-'),f'{d[:4]}-{d[4:6]}-{d[6:]}','nova' if i<0 else f'star{q}',round(268.5785 if i<0 else float(G['ra'][i]),4),round(-27.6099 if i<0 else float(G['de'][i]),4),'' if i<0 else round(float(G['v'][i]),3),'' if i<0 else round(float(G['c'][i]),2),round(float((b[ap]-np.nanmedian(b[ri])).sum()),2),int(c[yi,xi]),round(float(np.hypot(X-s,Y)),2)))
        if rows and rows[0][2]=='nova': W.writerows(rows); n+=len(rows)
print('rows',n)
# cutouts, median of the days on which both Decembers show the place well
S={}
for nm,cam,y,ds in (('ccor1_2025','c1','2025',(16,17,18,19,21,22,23,24)),('ccor1_2026','c1','2026',(17,18,19,23,24)),('ccor2_2026','c2','2026',(16,17,18,19,20,21,22,23,24))):
    B=[]
    for d in ds:
        z=np.load(f'data/st/{cam}_{y}12{d:02d}.npz'); x=int(lo/PX)-int(z['ix0']); yy=int(la/PX)-int(z['iy0']); b=z['m'][yy-75:yy+76,x-75:x+76].astype(float)
        if b.shape==(151,151): B.append(b-np.nanmedian(b))
    S[nm]=np.nanmedian(B,0).astype('f4'); print(nm,len(B),np.nanmax(S[nm][70:81,70:81]))
np.savez_compressed(O+'cutouts.npz',**S)
