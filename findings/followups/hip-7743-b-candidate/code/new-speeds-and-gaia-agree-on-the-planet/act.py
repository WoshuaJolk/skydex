# activity: calcium H and K, H-alpha, line width and depth, against the speeds
import glob,json
import numpy as np
from astropy.io import fits
from scipy.stats import spearmanr
from scipy.optimize import curve_fit
R=json.load(open('rvs.json')); C=299792.458
D={}
for f in glob.glob('sp/*.fits'):
    h=fits.open(f); H=h[0].header; D[round(H['MJD-OBS']+H['EXPTIME']/2/86400,4)]=(h[1].data['WAVE'][0].astype(float),h[1].data['FLUX'][0].astype(float))
# systemic speed from the sodium/Halpha core
def vel(w,y):
    m=(w>6540)&(w<6585); i=np.convolve(y,np.ones(15)/15,'same')[m].argmin(); return (w[m][i]/6562.808-1)*C
V0=np.median([vel(*D[round(r['mjd'],4)]) for r in R]); print('star speed about %.1f km/s'%V0)
out=[]
lines=np.array([5250.21,5434.52,5576.09,6173.33,6240.65,6151.62,5379.57,5141.74,5247.05,5506.78])   # isolated iron lines
for r in R:
    w,y=D[round(r['mjd'],4)]; w=w/(1+V0/C); I=lambda a,b:y[(w>a)&(w<b)].mean(); T=lambda c,h:np.average(y[abs(w-c)<h],weights=1-abs(w-c)[abs(w-c)<h]/h)
    S=(T(3968.47,1.09)+T(3933.66,1.09))/(I(3891.07,3911.07)+I(3991.07,4011.07)); Ha=y[abs(w-6562.808)<.8].mean()/(.5*(I(6545.5,6556.2)+I(6575,6584)))
    x=np.arange(-14,14.01,.4); p=np.mean([(lambda q:q/np.percentile(q,90))(np.interp(l*(1+x/C),w,y)) for l in lines],0)
    g=lambda x,a,m,s,c:c-a*np.exp(-.5*((x-m)/s)**2); q,_=curve_fit(g,x,p,[.5,0,3,1]); out.append((S,Ha,abs(q[2])*2.355,q[0]))
A=np.array(out); t=np.array([r['mjd'] for r in R]); v=np.array([r['rv'] for r in R]); sn=np.array([r['snr'] for r in R]); old=t<57177
for r,a in zip(R,A): print('%.2f rv %6.1f snr %.0f  S %.3f  Ha %.4f width %.3f depth %.3f'%(2000+(r['mjd']-51544.5)/365.25,r['rv'],r['snr'],*a))
v2=v.copy(); 
from fitrv import fit1
off=fit1()[1]; v2[old]-=off[0]; v2[~old]-=off[1]
ok=sn>18
for n,a in zip(('S','Halpha','width','depth'),A.T):
    b=a.copy(); 
    if n in('width','depth'): b[old]-=np.median(b[old])-np.median(b[~old])
    print(n,'Spearman r %.2f p %.2f (all), %.2f p %.2f (after 2015)'%(*spearmanr(b[ok],v2[ok]),*spearmanr(b[ok&~old],v2[ok&~old])))
cr=np.array([r['crx'] for r in R]); print('colour slope r %.2f p %.2f'%spearmanr(cr,v2)); b=np.array([r['blue'] for r in R]); rd=np.array([r['red'] for r in R]); s=np.polyfit(rd[~old],b[~old],1); print('blue against red speeds, slope %.2f after 2015'%s[0])
json.dump([dict(mjd=float(a),S=float(b[0]),Ha=float(b[1]),width=float(b[2])) for a,b in zip(t,A)],open('act.json','w'))
