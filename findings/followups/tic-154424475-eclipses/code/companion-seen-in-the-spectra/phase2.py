"""Where is the second eclipse, and is anything there?"""
import numpy as np,sys
from look import load
P,T0=45.094343,2833.53297
def geom(e,w):
    w=np.radians(w);f=lambda nu:(lambda E:(E-e*np.sin(E))/2/np.pi)(2*np.arctan(np.sqrt((1-e)/(1+e))*np.tan(nu/2)));wr=lambda x:(x+np.pi)%(2*np.pi)-np.pi
    a,b=wr(np.pi/2-w),wr(-np.pi/2-w);return (f(b)-f(a))%1,(1-e*e)/(1+e*np.cos(a)),(1-e*e)/(1+e*np.cos(b))
if __name__=='__main__':
    for e,w in((.60,111),(.62,111),(.62,115),(.64,113),(.655,113.7)):print('e %.3f w %.1f second at phase %.3f, distances/a main %.3f second %.3f'%((e,w)+geom(e,w)))
    T,L=[],[]
    for s in(16,17,56,57,76,77,83,84):
        t,l=load(s,2.);b=np.floor(t/.0417);u=np.unique(b);tt=np.array([t[b==i].mean() for i in u]);ll=np.array([np.median(l[b==i]) for i in u]);ph=((tt-T0)/P+.5)%1-.5;m=np.array([np.median(ll[(abs(tt-x)<.7)&(abs(tt-x)>.17)&(abs(ph)>.004)]) if ((abs(tt-x)<.7)&(abs(tt-x)>.17)&(abs(ph)>.004)).sum()>6 else np.nan for x in tt]);k=np.isfinite(m);T+=list(tt[k]);L+=list((ll/m)[k])
    T,L=np.array(T),np.array(L);ph=((T-T0)/P)%1;print(len(T))
    D=[]
    for c in np.arange(.02,.98,.001):
        k=abs(ph-c)*P<.07
        if k.sum()>3:D.append((np.median(L[k])-1,c,k.sum()))
    D.sort();print('deepest',[(round(a*100,2),round(b,3),n) for a,b,n in D[:12]]);z=[a for a in D if .3<a[1]<.75];print('range .30-.75: covered',len(z),'of 450; deepest',[(round(a*100,2),round(b,3),n) for a,b,n in z[:6]],'scatter %.2f%%'%(np.std([a[0] for a in z])*100))
