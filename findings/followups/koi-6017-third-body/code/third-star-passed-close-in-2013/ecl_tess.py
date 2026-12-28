"""Own TESS eclipse times of KOI-6017, one per sector, straight from the TESScut pixels (star's own barycentre)"""
import sys,io,zipfile,numpy as np
sys.path.insert(0,'../r103')
from bary import shift
from astropy.io import fits
import warnings;warnings.filterwarnings('ignore')
RA,DE=292.174471,41.29064;P,T0=5.262654246,135.626897+2454833-2457000
def lc(s,ap):
    z=zipfile.ZipFile(f'tc/{s}.zip');f=fits.open(io.BytesIO(z.read(z.namelist()[0])));h=f[1].data;o,k=shift(f,RA,DE);t=np.array(h['TIME'],float)+o;F=np.array(h['FLUX'],float);q=(h['QUALITY']==0)&k&np.isfinite(F).all((1,2))
    t,F=t[q],F[q];n=F.shape[1];c=n//2;yy,xx=np.mgrid[:n,:n];m=np.hypot(yy-c,xx-c)<=ap;med=np.median(F,0);bg=med<=np.quantile(med[~m],.3);y=F[:,m].sum(1)-np.median(F[:,bg],1)*m.sum();return t,y
def tmpl(x,w,ing):  # trapezoid of total length w
    return np.clip((w/2-abs(x))/ing,0,1)
if __name__=='__main__':
    for s in (14,40,41,54,55,74,75,81,82):
        for ap in (1,1.5):
            t,y=lc(s,ap);E=np.round((t-T0)/P);x=(t-T0-E*P)*24;u=abs(x)<9;exp=np.median(np.diff(t))*24;w=3.36+exp*.3;ing=.75+exp*.5
            ep=[e for e in np.unique(E[u]) if ((E==e)&u&(abs(x)<2.0)).sum()*exp>2 and ((E==e)&u&(x<-2.2)).sum()*exp>2 and ((E==e)&u&(x>2.2)).sum()*exp>2]
            if not ep:print(s,ap,'no full eclipse');continue
            best=[]
            D=np.arange(-60,60.1,1)/60;c=np.zeros(len(D));res=[]
            for j,d in enumerate(D):
                tot=0;A=[];Y=[];
                cols=1+3*len(ep);R=[]
                n=sum(((E==e)&u).sum() for e in ep);M=np.zeros((n,cols));V=np.zeros(n);k=0
                for a,e in enumerate(ep):
                    g=(E==e)&u;m=g.sum();md=np.median(y[g]);M[k:k+m,0]=-tmpl(x[g]-d,w,ing);M[k:k+m,1+3*a:4+3*a]=np.vander(x[g]/9,3);V[k:k+m]=y[g]/md;k+=m
                q=np.linalg.lstsq(M,V,rcond=None)[0];r=V-M@q;sg=1.4826*np.median(abs(r));ok=abs(r)<4*sg;q=np.linalg.lstsq(M[ok],V[ok],rcond=None)[0];r=np.clip(V-M@q,-4*sg,4*sg);c[j]=(r**2).sum();res.append(q[0]);sd=r.std()
            j=c.argmin();s2=c[j]/(n-cols);z=np.polyfit(D[max(0,j-12):j+13],c[max(0,j-12):j+13]/s2,2);print(s,ap,'eclipses',len(ep),'exp %.1f min'%(exp*60),'depth %.4f'%res[j],'noise %.4f'%sd,'O-C %.1f +- %.1f min'%(-z[1]/2/z[0]*60,60/np.sqrt(z[0])),'mid BTJD %.2f'%np.mean([T0+e*P for e in ep]))
