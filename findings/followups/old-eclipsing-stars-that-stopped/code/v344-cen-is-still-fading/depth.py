"""Eclipse depth in each TESS sector from the light lost (electrons per second), so blended light does not matter"""
import numpy as np,pandas as pd
from trend import tri,W
from tess import F
P,t0=1.891924,2458601.4606;v=pd.read_csv('tess_own.csv');Y=lambda b:2000+(b-2451544.5)/365.25;out=[]
def model(t,tt,bgx):
    f=((t-tt)/P+.5)%1-.5;w=2*np.pi*f;g=np.cumsum(np.r_[0,np.diff(t)>1.]);C=[]
    for i in range(g.max()+1):
        j=g==i
        if j.sum()<30:continue
        x=np.where(j,(t-t[j].mean())/6,0)
        C+=[j*1.,x,x*x*j,x**3*j]
    return np.column_stack(C+[bgx,np.cos(w),np.sin(w),np.cos(2*w),np.sin(2*w),tri(f),tri((f%1)-.5)]),g
def fit(t,y,b,tt):
    A,g=model(t,tt,(b-np.median(b))/np.std(b));k=(abs(A[:,:-7]).sum(1)>0)&(abs(b-np.median(b))<6*1.48*np.median(abs(b-np.median(b))))
    for _ in range(8):
        c=np.linalg.lstsq(A[k],y[k],rcond=None)[0];r=y-A@c;s=1.48*np.median(abs(r[k]));k=k&(abs(r)<4.5*s)
    return c,s,k,(r[k]**2).mean()
rng=np.random.default_rng(5)
if __name__=='__main__':
    for a in('f15','f21','f29'):
        print('aperture',a)
        for s,x in v.groupby('sector'):
            t,y,b=x.bjd.values,x[a].values,x.bg.values
            tt=t0+min(np.linspace(-.02,.02,41),key=lambda d:fit(t,y,b,t0+d)[3]);c,sc,k,_=fit(t,y,b,tt);cy=np.round((t-tt)/P);u=np.unique(cy);B=[]
            for _ in range(60):
                i=np.sort(np.concatenate([np.flatnonzero(cy==q) for q in rng.choice(u,len(u))]))
                A,_g=model(t,tt,(b-np.median(b))/np.std(b));i=i[k[i]];z=np.linalg.lstsq(A[i],y[i],rcond=None)[0];B.append((-z[-2]/F,z[-4]/F,z[-2]/z[-4],-z[-1]/F))
            e=np.std(B,0);D,w,D2=-c[-2]/F,c[-4]/F,-c[-1]/F;print('  sector %3d %.2f main %.4f +- %.4f of the light, wave %.4f +- %.4f, main/wave %.2f +- %.2f, second %.4f +- %.4f, scatter %.4f, own time %+.4f d'%(s,Y(t.mean()),D,e[0],w,e[1],D/w,e[2],D2,e[3],sc/F,tt-t0))
            if a=='f21':out.append((s,Y(t.mean()),D,e[0],w,e[1],D2,e[3]))
    pd.DataFrame(out,columns='sector year main emain wave ewave second esecond'.split()).round(5).to_csv('tess_depth.csv',index=False)
