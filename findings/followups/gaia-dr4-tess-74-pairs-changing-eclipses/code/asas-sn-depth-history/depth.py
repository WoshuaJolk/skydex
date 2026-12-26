"""Does ASAS-SN see the same change of eclipse depth as TESS? Constant eclipses against eclipses that follow the TESS depths of the entry, times one free scale (neighbour light)."""
import numpy as np,pandas as pd,glob,os,sys
from multiprocessing import Pool
T=pd.concat([pd.read_csv(f't/table{i}_{n}.csv',dtype={'number':str}) for i,n in((1,'changing_pairs'),(2,'probable_pairs'))]).set_index('number')
import re
def hist(s):return np.array([[float(a),float(b),float(c)] for a,b,c in re.findall(r'(\d{4}\.\d): (-?[\d.]+) \+/- ([\d.]+)',str(s))])
def load(n):
    d=pd.read_csv(f'v3/{n}.csv',comment='#');d=d[(d.detected==1)&(d.quality==0)&(d.mag<20)].copy();d['t']=d.bjd-2457000;d['z']=d.camera+d.field+d.band+d.curve.astype(str)
    d['yr']=np.floor((d.t-1400)/365.25);d=d[d.groupby('z').mag.transform('size')>40]
    d['m0']=d.groupby(['z','yr']).mag.transform('median');d['n']=d.groupby(['z','yr']).mag.transform('size');zz=d.groupby('z').mag.transform('median');d['m0']=np.where(d.n>=15,d.m0,zz)
    d['f']=10**(-.4*(d.mag-d.m0));d['s']=d.groupby('z').f.transform(lambda v:1.4826*np.median(abs(v-np.median(v))));d['s']=np.hypot(d.s,.004);return d[(d.f>.3)&(d.f<1+5*d.s)&(d.s<.12)].sort_values('t')
yr=lambda t:2014.936+(t)/365.25                               # BTJD to year
K=lambda x,w:np.exp(-.5*abs(x/w)**3)
def prep(n):
    r=T.loc[n];m,s=hist(r.main_eclipse_depth_pct),hist(r.second_eclipse_depth_pct);return r,m,s
def cols(t,r,m,s,P,t0,w,shift=0.):
    ph=(t-t0)/P-shift;a=(ph+.5)%1-.5;p2=r.phase_of_second_eclipse;y=yr(t);A=K(a*P,w);Dm=np.interp(y,m[:,0],m[:,1])/100;C=[A];D=A*Dm
    if len(s) and np.isfinite(p2):b=(ph-p2+.5)%1-.5;B=K(b*P,w);C.append(B);D=D+B*np.interp(y,s[:,0],s[:,1])/100
    return np.array(C),D
def fit(n,shift=0.,full=False):
    r,m,s=prep(n);d=load(n);t,f,e=d.t.values,d.f.values,d.s.values;y=(1-f)/e;out=[];P0=r.period_d;T0=r.mid_eclipse_btjd;L=np.ptp(t)
    nc=max(abs(t-T0).max()/P0,1);best=None
    ws=[x for x in(.04,.06,.09,.13,.18,.25) if x<P0*.09]or[P0*.04]
    for w in ws:
        dd=w*.4
        for a in np.arange(-3,4)*dd:                             # shift of the zero time
            for b in np.arange(-6,7)*dd/nc:                       # change of the period
                C,D=cols(t,r,m,s,P0+b,T0+a,w,shift);o=1/e
                M=np.vstack([C,np.ones(len(t))])*o;g=M@M.T+1e-9*np.eye(len(M));v=M@y;q=np.linalg.solve(g,v);G=q@v          # gain in chi2 over no eclipse at all
                M2=np.vstack([D,np.ones(len(t))])*o;g2=M2@M2.T+1e-9*np.eye(2);v2=M2@y;q2=np.linalg.solve(g2,v2);H=q2@v2
                z=(max(G,H),G,H,w,a,b,q[:-1],q2[0],1/np.sqrt(np.linalg.inv(g2)[0,0]))
                if best is None or z[0]>best[0]:best=z
                out.append((G,H))
    out=np.array(out);base=(y@(1/e))**2/((1/e)@(1/e));sc=max(1,np.median((y-0)**2)/.455)
    return dict(n=n,N=len(t),const=(out[:,0].max()-base)/sc,tess=(out[:,1].max()-base)/sc,w=best[3],a=best[4],b=best[5],scale=best[7],escale=1/best[8]*np.sqrt(sc),y0=yr(t.min()),y1=yr(t.max()))
if __name__=='__main__':
    N=[os.path.basename(f)[:-4] for f in glob.glob('v3/*.csv')];N=[n for n in N if T.loc[n].g_mag<14.9]
    with Pool(8) as p:R=pd.DataFrame(p.map(fit,N))
    R['gain']=R.tess-R.const;R['dep']=[hist(T.loc[n].main_eclipse_depth_pct)[:,1].max() for n in R.n];R['kind']=[T.loc[n].change for n in R.n];R.to_csv('fit.csv',index=False);print(R.sort_values('gain').round(2).to_string(index=False))
