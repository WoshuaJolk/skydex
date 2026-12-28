"""Time, depth and width of each eclipse from ZTF (r, g) and ASAS-SN (V, g; other stars add light)."""
import numpy as np,pandas as pd,json;from scipy.optimize import least_squares
P,T0=385.56,58702.2;n=pd.read_csv('nights.csv');z=pd.read_csv('src/ztf_dr24_photometry.csv');z=z[z.band.isin(['g','r'])];z=z.assign(mjd=z.heliocentric_mjd,k=np.floor(z.heliocentric_mjd))
z=z.groupby(['k','band']).agg(mjd=('mjd','mean'),y=('fading_mag','median')).reset_index();z['cyc']=((z.mjd-T0)/P).round().astype(int);z['dt']=z.mjd-T0-P*z.cyc
z=z[(abs(z.dt)<20)&z.cyc.between(0,4)];a=n[(abs(n.dt)<20)&n.cyc.between(-4,4)]
CR={'r':1.,'g':1.36,'V':1.16}                 # fading relative to r; V between the two
CY=range(-4,5)
def fade(x,tc,D,w1,w2,p):y=x-tc;return D*np.exp(-np.log(2)*(abs(y)/np.where(y<0,w1,w2))**p)
def unpack(q):return q[0],q[1],{c:q[2+4*i:6+4*i] for i,c in enumerate(CY)}
def res(q,parts=False):
    fV,fg,E=unpack(q);p=3.;R=[]
    zm=np.zeros(len(z));am=np.ones(len(a))
    for c in CY:
        tc,D,w1,w2=E[c];i=(z.cyc==c).values;j=(a.cyc==c).values
        zm[i]=fade(z.dt.values[i],tc,D,w1,w2,p)*np.array([CR[b] for b in z.band[i]])
        A=fade(a.dt.values[j],tc,D,w1,w2,p)*np.array([CR[b] for b in a.band[j]]);f=np.where(a.band[j]=='V',fV,fg);am[j]=1-f*(1-10**(-.4*A))
    r1=(z.y.values-zm)/np.hypot(.05,.08*zm);r2=(a.rel.values-am)/a.e.values
    if parts:return zm,am,r1,r2
    w=[(E[c][2]-5)/1. for c in CY]+[(E[c][3]-5)/1. for c in CY]
    return np.r_[r1,r2,(fV-.75)/.05,(fg-.68)/.1,w,[E[c][0]/6 for c in CY],[(E[c][1]-1.3)/1. for c in CY]]
def fit(sel=None):
    q0=np.r_[.75,.68,np.tile([0,1.3,5,5],9)].astype(float);q0[2+4*2]=-2
    lo=np.r_[.4,.4,np.tile([-9,0,1.5,1.5],9)];hi=np.r_[1,1,np.tile([9,5,10,10],9)];return least_squares(res,q0,bounds=(lo,hi),loss='soft_l1',x_scale=np.r_[.05,.05,np.tile([.5,.1,.5,.5],9)])
if __name__=='__main__':
    r=fit();C=np.linalg.pinv(r.jac.T@r.jac);er=np.sqrt(np.diag(C));fV,fg,E=unpack(r.x);print('share of the light from the star: V %.2f+-%.2f g %.2f+-%.2f'%(fV,er[0],fg,er[1]));zm,am,r1,r2=res(r.x,True);print('chi2 ZTF %.0f/%d ASAS-SN %.0f/%d'%((r1**2).sum(),len(r1),(np.clip(r2,-5,5)**2).sum(),len(r2)))
    o=[]
    for i,c in enumerate(CY):
        e=er[2+4*i:6+4*i];tc,D,w1,w2=E[c];j=(a.cyc==c).values;mid=tc+(w2-w1)/2;J=np.array([1,0,-.5,.5]);cv=C[2+4*i:6+4*i,2+4*i:6+4*i];em=np.sqrt(J@cv@J);J2=np.array([0,0,1,1]);ew=np.sqrt(J2@cv@J2)
        gain=(np.clip((a.rel.values[j]-1)/a.e.values[j],-9,9)**2-np.clip(r2[j],-9,9)**2).sum();o.append((c,T0+P*c+mid,em,D,e[1],w1+w2,ew));print('cycle %d %.1f  middle %+.2f+-%.2f  r depth %.2f+-%.2f  half-depth width %.1f+-%.1f  ASAS-SN gain %.0f (n %d)'%(c,T0+P*c,mid,em,D,e[1],w1+w2,ew,gain,j.sum()))
    o=pd.DataFrame(o,columns='c t et D eD w ew'.split());o.to_csv('eclipses.csv',index=False)
    for lab,s in(('2019-2022',o.c.between(0,3)),('2015-2018',o.c<0),('2016-2023',o.c>-4),('all',o.c>-9)):
        x=o[s];w=1/np.hypot(x.et,.5);p,cv=np.polyfit(x.c,x.t,1,w=w,cov='unscaled');print(lab,'P %.2f+-%.2f T0 %.2f'%(p[0],cv[0,0]**.5,p[1]),'left over',(x.t-np.polyval(p,x.c)).round(1).tolist(),'chi2 %.1f'%(((x.t-np.polyval(p,x.c))*w)**2).sum())
    s=o.c.between(0,3);print('mean r depth 2016-2018',np.average(o.D[o.c.between(-3,-1)],weights=1/o.eD[o.c.between(-3,-1)]**2),'2019-2022',np.average(o.D[s],weights=1/o.eD[s]**2))
    for f in(.6,.7,.8,.9,1.):
        q=r.x.copy();pr=[]
        for c in(-3,-2,-1):
            j=(a.cyc==c)&(abs(a.dt+1.5)<4);m=a[j].rel.min();pr.append(round(-2.5*np.log10(max(1-(1-np.average(a[j].rel,weights=1/a[j].e**2))/f,.01)),2))
        print('if the star gives',f,'of the V light: mean V fading within 4 d of the middle',pr)
