# duration of each transit alone, with several baselines, windows and light curves
import sys; sys.argv=['x','1','0']
import glob,numpy as np
from astropy.io import fits
exec(open('shape.py').read().split("n=24;")[0])
from scipy.optimize import least_squares
def get(s,f,c,col,win):
    n={6:0,33:1,88:3}[s]; h=fits.open(glob.glob(f)[0])[1].data; y=h[col].astype(float); t=h['TIME'].astype(float); k=np.isfinite(t+y)&(h['QUALITY']==0)&(abs(t-T0-n*PS)<win); k&=abs((t-TI+PI/2)%PI-PI/2)>.12; t,y=t[k]-T0-n*PS,y[k]
    b=144 if c<30 else 48; i=np.floor(t*b).astype(int); u=np.unique(i); t,y=np.array([t[i==j].mean() for j in u]),np.array([np.median(y[i==j]) for j in u]); return t,y/np.median(y[abs(t)>.25]),(10 if c<30 else 30)/1440
for s,f,c,cols in((6,'lc/hlsp*s0006-*',30,('SAP_FLUX','KSPSAP_FLUX')),(33,'lc/hlsp*s0033-*',10,('SAP_FLUX','KSPSAP_FLUX')),(88,'lc/tess*s0088-*',10,('SAP_FLUX','PDCSAP_FLUX')),(88,'lc/hlsp*s0088-*',10,('SAP_FLUX','DET_FLUX'))):
    for col in cols:
        for win in(.5,.75,1.):
            t,y,cc=get(s,f,c,col,win); out=[]
            for deg in(1,2,3):
                def res(q): m=model(t,abs(q[0]),.2,q[1],q[2],cc); X=np.c_[tuple(m*t**i for i in range(deg+1))]; return (y-X@np.linalg.lstsq(X,y,rcond=None)[0])*2000
                r=min((least_squares(res,[.05,v0,0],x_scale=[.01,1,.02],diff_step=.01) for v0 in(5,6)),key=lambda r:r.cost); C=np.linalg.inv(r.jac.T@r.jac)*2*r.cost/(len(t)-4-deg); T=48*np.sqrt((1+r.x[0])**2-.04)/r.x[1]; out.append('deg%d %.2f+-%.2f h, p %.4f, mid %+.0f min, rms %.0f'%(deg,T,T*C[1,1]**.5/r.x[1],r.x[0],r.x[2]*1440,r.fun.std()*500))
            print('S%d %s %s win %.2f n %d'%(s,f[3:7],col,win,len(t)),' | '.join(out))
t,y,c=get(88,'lc/tess*s0088-*',10,'SAP_FLUX',.6)
i=np.floor(t*24).astype(int); print('S88 SPOC SAP hourly ppm:',[(int(j),round((np.mean(y[i==j])-1)*1e6)) for j in np.unique(i)])
t,y,c=get(33,'lc/hlsp*s0033-*',10,'SAP_FLUX',.6); i=np.floor(t*24).astype(int); print('S33 hourly ppm:',[(int(j),round((np.mean(y[i==j])-1)*1e6)) for j in np.unique(i)])
t,y,c=get(6,'lc/hlsp*s0006-*',30,'SAP_FLUX',.6); i=np.floor(t*24).astype(int); print('S6 hourly ppm:',[(int(j),round((np.mean(y[i==j])-1)*1e6)) for j in np.unique(i)])
