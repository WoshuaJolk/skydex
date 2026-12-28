"""Is the 12-day light change of TESS sector 86 in 14 years of ASAS-SN data?"""
import pandas as pd,numpy as np
d=pd.read_csv('asassn.csv',comment='#');d=d[(d.quality==0)&(d.detected==1)]
P=1/np.linspace(1/400,1/1.5,60000)
def ls(t,y,w):
    out=np.empty(len(P))
    for i in range(0,len(P),500):
        a=2*np.pi*t[None]/P[i:i+500,None];c,s=np.cos(a),np.sin(a);out[i:i+500]=np.hypot(2*(c*w*y).sum(1),2*(s*w*y).sum(1))/w.sum()
    return out
for b,g in d.groupby('band'):
    cam=[c for c in g.columns if 'cam' in c.lower()];g=g.copy();g['m']=g.mag
    k=cam[0] if cam else None
    g['m']-=g.groupby(k).mag.transform('median') if k else g.mag.median()
    g=g[abs(g.m)<.1];g['y']=g.m-g.groupby([k,(g.bjd//120)]).m.transform('median') if k else g.m
    t=g.bjd.values;e=np.hypot(g.mag_err.values,.012);w=1/e**2;A=ls(t,g.y.values,w)*1000;i=A.argsort()[::-1][:400];top=[]
    for j in i:
        if all(abs(1/P[j]-1/P[q])>.002 for q in top):top.append(j)
        if len(top)==6:break
    z=(P>11.3)&(P<12.7);inj=ls(t,g.y.values+.0098*np.sin(2*np.pi*t/12.),w)*1000
    print(b,len(g),'scatter %.1f mmag; highest between 11.3 and 12.7 d: %.2f mmag at %.2f d; typical peak (99%%) %.2f; with a made-up 9.8 ppt signal: %.1f'%(g.y.std()*1000,A[z].max(),P[z][A[z].argmax()],np.percentile(A,99),inj[z].max()),'| highest of all',[(round(P[j],2),round(A[j],2)) for j in top],flush=True)
