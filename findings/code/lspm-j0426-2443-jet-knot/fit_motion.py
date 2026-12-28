"""Straight-line motion of the knot from positions.csv, second_measurement.csv and published_places.csv (arcsec east and north of the protostar IRAS 04239+2436, taken at RA 66.734583, Dec +24.726472).
uv run --with numpy,pandas python fit_motion.py"""
import numpy as np,pandas as pd
t=pd.read_csv('positions.csv'); q=t[t.used=='yes']; KMS=4.74*129   # 129 pc: Galli et al. 2019
def fit(d,k,at=None):
    A=np.c_[np.ones(len(d)),d.year-1950.94]; V=np.linalg.inv(A.T@A); r=[]
    for a in('east','north'):
        y=d[f'{k}_{a}_arcsec'].values; c=np.linalg.lstsq(A,y,rcond=None)[0]; s=np.sqrt(((y-A@c)**2).sum()/(len(d)-2)); r.append((c[0],c[1],np.sqrt(V[1,1])*s,s,np.sqrt(V[0,0])*s))
    (x,vx,ex,sx,x0),(y,vy,ey,sy,y0)=r; mu=np.hypot(vx,vy); return dict(mu=mu,err=np.hypot(vx*ex,vy*ey)/mu,pa=np.degrees(np.arctan2(vx,vy)),scatter=(sx,sy),closest=1950.94-(x*vx+y*vy)/mu**2,miss=abs(x*vy-y*vx)/mu,at1950=(x,x0,y,y0))
for k,n in(('centre','centre of light'),('brightest','brightest point')):
    f=fit(q,k); print(f"{n}: {f['mu']:.3f} +- {f['err']:.3f} arcsec/yr toward position angle {f['pa']:.0f} deg = {KMS*f['mu']:.0f} km/s across the sky; scatter {f['scatter'][0]:.2f}, {f['scatter'][1]:.2f} arcsec; nearest to the protostar ({f['miss']:.1f} arcsec) in {f['closest']:.0f}")
f=fit(q[q.year>1980],'centre'); a,ea,b,eb=f['at1950']; m=q[q.year<1960].iloc[0]; print(f"images of 1989-2020 alone: {f['mu']:.3f} arcsec/yr; they put the knot in 1950.94 at ({a:.1f} +- {ea:.1f}, {b:.1f} +- {eb:.1f}) arcsec; the 1950 plate has it at ({m.centre_east_arcsec:.1f}, {m.centre_north_arcsec:.1f})")
f=fit(q,'centre'); c=np.cos(np.radians(24.726472)); print('LSPM place for 2000.0:',round((66.743683-66.734583)*c*3600,1),round((24.732185-24.726472)*3600,1),'; line at 2000.0:',round(f['at1950'][0]+49.06*f['mu']*np.sin(np.radians(f['pa'])),1),round(f['at1950'][2]+49.06*f['mu']*np.cos(np.radians(f['pa'])),1))
# checks
g=lambda t_,k:[round(float(f[0]+(t_-1950.94)*f[1]),1) for f in(np.linalg.lstsq(np.c_[np.ones(len(q)),q.year-1950.94],q[f'{k}_{a}_arcsec'].values,rcond=None)[0] for a in('east','north'))]
l=t[t.image.str.contains('Lopez')].iloc[0]; print('line for the brightest point at 2016.87 (November 2016):',g(2016.87,'brightest'),'; published place of HH 300D (Lopez et al. 2021):',[float(l.brightest_east_arcsec),float(l.brightest_north_arcsec)])
d=(((4+26/60+58.2/3600)*15-66.734583)*c*3600,((24+43/60+53/3600)-24.726472)*3600); p=g(1993.85,'centre'); print('line for the centre of light at 1993.85 (8 November 1993):',p,'; published place of the outer knot HH 300D2 (Gomez et al. 1997):',[round(float(v),1) for v in d],f'; {np.hypot(p[0]-d[0],p[1]-d[1]):.1f} arcsec apart')
o=q[q.year<2020.5]; six=pd.concat([o,q[q.year>2020.5].mean(numeric_only=True).to_frame().T]); print('the two images of 2020-11-23 taken as one (six dates):',*(f"{n} {fit(six,k)['mu']:.3f} +- {fit(six,k)['err']:.3f};" for k,n in(('centre','centre'),('brightest','brightest'))))
e=pd.concat([q[~q.image.str.contains('Palomar')],t[t.image.str.contains('Edinburgh')]]); f=fit(e,'centre'); print(f"Edinburgh scan of 1950, SDSS and DECam only: {f['mu']:.3f} +- {f['err']:.3f} arcsec/yr toward {f['pa']:.0f} deg")
# second measurement of the same images, separate code
w=pd.read_csv('second_measurement.csv'); w=w[w.used=='yes']
for k,n in(('centre','centre of light'),('brightest','brightest point'),('ellipse','fitted ellipse')):
    f=fit(w,k); print(f"second measurement, {n}: {f['mu']:.3f} +- {f['err']:.3f} arcsec/yr toward {f['pa']:.0f} deg = {KMS*f['mu']:.0f} km/s; nearest to the protostar ({f['miss']:.1f} arcsec) in {f['closest']:.0f}")
f=fit(w[w.year>1980],'centre'); a,ea,b,eb=f['at1950']; m=w[w.year<1960].iloc[0]; print(f"second measurement, 1989-2020 alone put the knot in 1950.94 at ({a:.1f} +- {ea:.1f}, {b:.1f} +- {eb:.1f}); the 1950 plate has it at ({m.centre_east_arcsec:.1f}, {m.centre_north_arcsec:.1f})")
# places published by other people
z=pd.read_csv('published_places.csv'); z['p_east_arcsec']=(z.ra_deg-66.734583)*c*3600; z['p_north_arcsec']=(z.dec_deg-24.726472)*3600
f=fit(z,'p'); print(f"five published places, 1950-2016: {f['mu']:.3f} +- {f['err']:.3f} arcsec/yr toward {f['pa']:.0f} deg = {KMS*f['mu']:.0f} km/s; nearest to the protostar ({f['miss']:.1f} arcsec) in {f['closest']:.0f}")
print(z[['year','p_east_arcsec','p_north_arcsec']].round(1).to_string(index=False,header=False))
print('catalogues: LSPM',round(float(np.hypot(.362,.198)),3),'toward',round(float(np.degrees(np.arctan2(.362,.198)))),'deg; Luyten 0.438 toward 65 deg')
