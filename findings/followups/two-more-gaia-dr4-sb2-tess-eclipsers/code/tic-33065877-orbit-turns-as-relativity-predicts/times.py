"""Single eclipse times from TESS pixels with a shape built from all eclipses of the same kind. usage: times.py d|e"""
import glob,sys,numpy as np,pandas as pd
from astropy.io import fits
from astropy.wcs import WCS
from scipy.optimize import least_squares
from bary import shift
RAW='raw' in sys.argv    # raw = times as TESScut gives them
CF=dict(g=(30.0920194,3656.94389,.41524,88.612134,-27.113713,2.875,9.625),h=(26.4552966,4109.40493,.28345,301.12366,-68.709911,3.94,4.02));KEY=sys.argv[1] if len(sys.argv)>1 and sys.argv[1] in CF else 'g';P,T0,PH,RA,DE,H1,H2=CF[KEY]
def load(s,rad):
    f=fits.open(glob.glob(f'tc{KEY}/s{s}/*.fits')[0]);h=f[1].data;x,y=WCS(f[2].header).all_world2pix(RA,DE,0);t=np.array(h['TIME'],float)+(0 if RAW else shift(f,RA,DE)[0]);F=np.array(h['FLUX'],float);g=(h['QUALITY']==0)&np.isfinite(t)&np.isfinite(F).all((1,2))
    if g.sum()<100:return None
    t,F=t[g],F[g];yy,xx=np.indices(F.shape[1:]);r=np.hypot(xx-x,yy-y);m=np.median(F,0);k=(r>3)&(m<np.percentile(m[r>3],40));return t,((F-np.median(F[:,k],1)[:,None,None])*np.clip(rad+.5-r,0,1)).sum((1,2))
def cuts(rad):
    o=[]
    for s in sorted(int(x.split('/s')[1]) for x in glob.glob(f'tc{KEY}/s*')):
        q=load(s,rad)
        if q is None:print('sector',s,'no data');continue
        t,l=q;exp=np.median(np.diff(t))*24
        for w,off,H in((1,0,H1),(2,PH,H2)):
            for n in range(-215,95):
                c=T0+(n+off)*P;d=(t-c)*24;k=abs(d)<max(min(3.3*H,20),1.9*H)
                if k.sum()*exp<2*H:continue
                D,V=d[k],l[k];o_=abs(D)>1.12*H;i=~o_
                if min((o_&(D<0)).sum(),(o_&(D>0)).sum())*exp<.4*H or i.sum()*exp<1.8*H:continue
                p=np.polyfit(D[o_],V[o_],1 if min((o_&(D<0)).sum(),(o_&(D>0)).sum())*exp<1.2*H else 2);V=V/np.polyval(p,D);sg=1.48*np.median(abs(V[o_]-1));o.append(dict(s=s,w=w,n=n,D=D,V=V,sg=sg,exp=exp,H=H,c=c))
    return o
def trap(d,p):return p[0]*np.clip((p[1]-abs(d))/(p[1]*p[2]),0,1)
def run(rad):
    E=[e for e in cuts(rad)];out=[]
    for w in(1,2):
        X=[e for e in E if e['w']==w];q=np.median([e['sg']/np.sqrt(e['exp']**-1) for e in X]);X=[e for e in X if e['sg']/np.sqrt(e['exp']**-1)<6*q];H=X[0]['H'];z=np.r_[1-min(np.median([e['V'].min() for e in X]),.999),H,.8]
        for e in X:
            r=min((least_squares(lambda p:1-trap(e['D']-p[0],[p[1],H,.8])+p[2]-e['V'],[t0,z[0],0],x_scale=[.02,.01,.001]) for t0 in(-.1,0,.1)),key=lambda r:r.cost);e['t']=r.x[0];e['a']=1.
        Y=[e for e in X if e['exp']<.2 and abs(e['t'])<.3];g=np.linspace(0,1.3*H,30)
        for it in range(4):
            d=np.concatenate([abs(e['D']-e['t']) for e in Y]);v=np.concatenate([(1-e['V'])/e['a'] for e in Y]);wt=np.concatenate([np.full(len(e['D']),1/e['sg']) for e in Y]);wt=wt*(1 if it==0 else (abs(v-np.interp(d,g,c))<6*np.median(abs(v-np.interp(d,g,c)))))
            A=np.maximum(0,1-abs(d[:,None]-g)/(g[1]-g[0]))*wt[:,None];S=np.diff(np.eye(30),2,axis=0)*z[0]**-1*3;c=np.linalg.lstsq(np.vstack([A,S]),np.r_[v*wt,np.zeros(28)],rcond=None)[0];c[g>1.1*H]=0;tm=lambda x:np.interp(abs(x),g,c,right=0)
            for e in X:
                u=(np.arange(7)-3)/7*e['exp'] if e['exp']>.3 else [0.];k=np.ones(len(e['D']),bool)
                for _ in range(2):
                    f=lambda p:((1-p[1]*np.mean([tm(e['D']-p[0]+q_) for q_ in u],0)+p[2]+p[3]*e['D']/10-e['V'])/e['sg']);r=least_squares(lambda p:f(p)[k],[e['t'],e['a'],0,0],x_scale=[.02,.02,.001,.001]);y=f(r.x);k=abs(y)<5*max(1,1.48*np.median(abs(y)))
                C=np.linalg.inv(r.jac.T@r.jac);rm=np.sqrt(np.mean(y[k]**2));e['r']=(r.x[0]*60,C[0,0]**.5*60*max(1,rm),r.x[1]*c[0],rm**2)
            m=np.median([e['r'][2]/c[0] for e in Y]);
            for e in X:e['t']=e['r'][0]/60;e['a']=e['r'][2]/c[0]/m
        for e in X:out.append((rad,e['s'],w,e['n'],e['c']+e['r'][0]/1440,*e['r'],e['exp']*60))
    return out
if __name__=='__main__':
    from multiprocessing import Pool
    with Pool(2) as p:R=sum(p.map(run,[1.6,2.6]),[])
    d=pd.DataFrame(R,columns='aperture sector which n t late_min err_min depth chi2 exposure_min'.split());d.to_csv(f'times_{KEY}{"_raw" if RAW else ""}.csv',index=False,float_format='%.8g');a=d[d.aperture==2.6].merge(d[d.aperture==1.6][['which','n','late_min']],on=['which','n'],suffixes=('','_small'),how='left');print(a.drop(columns='aperture').round(4).to_string())
