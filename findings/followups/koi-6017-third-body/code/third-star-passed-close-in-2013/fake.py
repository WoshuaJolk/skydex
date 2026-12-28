"""Fake eclipses put into the same TESS pixels at other phases: how far off are the measured times?"""
import numpy as np,sys
import ecl_tess as Z
from multiprocessing import Pool
def meas(t,y,T,s,D=np.arange(-60,60.1,2)/60):
    E=np.round((t-T)/Z.P);x=(t-T-E*Z.P)*24;u=abs(x)<9;ex=np.median(np.diff(t))*24;w=3.36+ex*.3;ing=.75+ex*.5
    ep=[e for e in np.unique(E[u]) if ((E==e)&(abs(x)<2)).sum()*ex>2 and ((E==e)&u&(x<-2.2)).sum()*ex>2 and ((E==e)&u&(x>2.2)).sum()*ex>2]
    if len(ep)<2:return None
    n=sum(((E==e)&u).sum() for e in ep);B=np.zeros((n,3*len(ep)));V=np.zeros(n);X=np.zeros(n);k=0
    for a,e in enumerate(ep):
        g=(E==e)&u;m=g.sum();B[k:k+m,3*a:3*a+3]=np.vander(x[g]/9,3);V[k:k+m]=y[g]/np.median(y[g]);X[k:k+m]=x[g];k+=m
    A=np.c_[-Z.tmpl(X,w,ing),B];r=V-A@np.linalg.lstsq(A,V,rcond=None)[0];ok=abs(r)<4*1.4826*np.median(abs(r));B,V,X=B[ok],V[ok],X[ok];q=np.linalg.qr(B)[0];V=V-q@(q.T@V);c=[];dep=[]
    for d in D:
        a=-Z.tmpl(X-d,w,ing);a=a-q@(q.T@a);p=(a@V)/(a@a);c.append((V@V)-p*p*(a@a) if p>0 else V@V);dep.append(p)
    c=np.array(c);j=c.argmin();s2=c[j]/(len(V)-q.shape[1]-2);l,h=max(0,j-6),j+7;z=np.polyfit(D[l:h],c[l:h]/s2,2);return -z[1]/2/z[0]*60,60/np.sqrt(max(z[0],1e-9)),dep[j],len(ep),(V@V-c[j])/s2,np.mean([T+e*Z.P for e in ep])
def job(s):
    t,y=Z.lc(s,1);real=meas(t,y,Z.T0,s);o=[];ex=np.median(np.diff(t))*24;R=np.random.default_rng(s)
    for f in np.arange(.08,.93,.02):
        if abs(f-.5)<.05:continue
        T=Z.T0+f*Z.P;d=R.uniform(-20,20)/60;E=np.round((t-T)/Z.P);x=(t-T-E*Z.P)*24;yy=y-np.median(y)*real[2]*Z.tmpl(x-d,3.36+ex*.3,.75+ex*.5);m=meas(t,yy,T,s)
        if m:o.append((m[0]-d*60,m[1]))
    o=np.array(o);return s,real,1.4826*np.median(abs(o[:,0])),np.median(o[:,1]),len(o),np.quantile(abs(o[:,0]),.9)
if __name__=='__main__':
    print('sector: O-C(min) formal | fakes: scatter, 90% within, median formal, n | depth, eclipses, gain')
    F=open('tess_times.csv','w');F.write('s,mid,oc,err\n')
    with Pool(9) as p:
        for s,r,sc,fm,n,q in p.imap(job,(14,40,41,54,55,74,75,81,82)):e=max(sc,q/1.645,r[1]);print(s,'%.1f %.1f | %.1f %.1f %.1f %d | %.4f %d %.0f'%(r[0],r[1],sc,q,fm,n,r[2],r[3],r[4]));F.write(f'{s},{r[5]:.2f},{r[0]:.1f},{e:.1f}\n')
