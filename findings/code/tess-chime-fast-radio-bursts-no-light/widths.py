# are the flashes of the third search as wide as the stars of the same cut-out, or narrower, as particle hits are?
# usage: widths.py <folder with cut-outs> <folder(s) with CHIME maps> map_calibration.json <match table> <out prefix of recount.py>
import sys
import numpy as np; src=open('recount.py').read().split("if __name__=='__main__':")[0]; exec(src)
from scipy.optimize import least_squares
from scipy.special import erf
def model(p,n=9):
    f,x,y,sx,sy,b=p; g=lambda c,s:.5*(erf((np.arange(n)-c+.5)/s/2**.5)-erf((np.arange(n)-c-.5)/s/2**.5)); return f*np.outer(g(y,abs(sy)+1e-3),g(x,abs(sx)+1e-3))+b
def fit(s): r=least_squares(lambda p:(model(p)-s).ravel(),[s.sum(),4,4,.6,.6,0],x_scale=[abs(s.sum())+1,.1,.1,.1,.1,1]); return r.x,(r.fun**2).sum()
def fitw(s,sx,sy): r=min((least_squares(lambda p:(model([p[0],p[1],p[2],sx,sy,p[3]])-s).ravel(),[s.sum(),4+u,4+v,0],x_scale=[abs(s.sum())+1,.1,.1,1]) for u in (-.3,.3) for v in (-.3,.3)),key=lambda r:r.cost); return (r.fun**2).sum()
E=pd.concat([pd.read_csv(f) for f in sorted(glob.glob(OUT+'_events_*.csv'))],ignore_index=True); E=E[(E['shape']>=.9)&(E.flux>=.75*flux(17))].reset_index(drop=True); O=[]
for (nm,sec),q in E.groupby(['name','sector']):
    z=np.load(f'{CUT}/{nm}_{sec}.npz'); P=[]
    for g in z['parts']:
        g=str(g); I=z[g+'cube']; k=int(z[g+'k']); P.append((I,k,WCS(fits.Header.fromstring(str(z[g+'hdr']))),int(z[g+'x0']),int(z[g+'y0'])))
    for e in q.itertuples():
        for I,k,w,x0,y0 in P:
            x,y=w.all_world2pix(e.ra,e.dec,0); x=int(round(float(x)))-x0; y=int(round(float(y)))-y0
            if not(6<=y<I.shape[1]-6 and 6<=x<I.shape[2]-6) or not np.isfinite(I[k,y,x]): continue
            j=k+e.moment; r=[i for i in (j-2,j-1,j+1,j+2) if 0<=i<len(I) and i!=k]; D=I[j]-I[r].mean(0); D=D-back(D); s=D[y-4:y+5,x-4:x+5]
            if not np.isfinite(s).all(): continue
            med=np.nanmedian(I[[i for i in range(len(I)) if i!=k]],0); M_=med-back(med,18); F=np.where(np.isfinite(filt(M_)),filt(M_),-1); W_=[]
            for yy,xx in zip(*np.nonzero((F==maximum_filter(F,11))&(F>400)&(F<3e4))):
                c=M_[yy-4:yy+5,xx-4:xx+5]
                if c.shape==(9,9) and np.isfinite(c).all():
                    t,rr=fit(c)
                    if (rr/81)**.5<.02*c.max(): W_.append((abs(t[3]),abs(t[4])))
            if len(W_)<5: O.append((e.Index,np.nan,np.nan,np.nan,np.nan,np.nan,len(W_))); break
            W_=np.array(W_); p,_=fit(s); a,b=np.median(W_,0); n=min(fitw(s,u,v) for u,v in ((.3,.3),(.3,.5),(.5,.3),(.45,.45))); st=fitw(s,a,b); O.append((e.Index,abs(p[3]),abs(p[4]),W_[:,0].min(),W_[:,1].min(),st/n,len(W_))); break
O=pd.DataFrame(O,columns='i wx wy smin_x smin_y ratio nstars'.split()).set_index('i'); E=E.join(O); E['narrow']=(E.wx<E.smin_x-.02)|(E.wy<E.smin_y-.02); E['starlike']=E.ratio<1
E.to_csv('widths.csv',index=False); print(E[['name','cad','moment','flux','snr','shape','wx','wy','smin_x','smin_y','ratio','narrow','starlike']].sort_values('flux',ascending=False).round(2).to_string())
print(E.groupby('moment')[['narrow','starlike']].sum(),E.groupby('moment').size()); h=E[E.flux>=.75*flux(15.5)]; print(h.groupby('moment')[['narrow','starlike']].sum())
from scipy.stats import binom,poisson; n=(E.moment==0).sum(); print('chance of',n,'or more of',len(E),'in one of five moments',binom.sf(n-1,len(E),.2))
s=E[E.starlike]; n=(s.moment==0).sum(); print('starlike',n,len(s),binom.sf(n-1,len(s),.2))
