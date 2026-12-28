"""Could the dip be an eclipse inside the hidden pair? Then it must repeat with the pair's short period"""
import numpy as np,json
LC=json.load(open('lc.json'));t=np.concatenate([np.array(v[0]) for v in LC.values()]);z=np.concatenate([np.array(v[1]) for v in LC.values()]);T0=2509.308
near=np.concatenate([np.array(v[0]) for k,v in LC.items() if k in('43','44','45')]);zn=np.concatenate([np.array(v[1]) for k,v in LC.items() if k in('43','44','45')])
def seen(P,t,z):   # number of covered repeats and the deepest one
    n=0;d=[]
    for k in range(int((t[0]-T0)/P)-1,int((t[-1]-T0)/P)+2):
        if k==0:continue
        m=abs(t-T0-k*P)<.06
        if m.sum()>=8:d.append(1-np.mean(z[m]))
    return d
G=np.exp(np.arange(np.log(.4),np.log(60),1e-3));ok=[]
for P in G:
    d=seen(P,near,zn);ok.append(len(d)==0 or min(d)>.03)
ok=np.array(ok)
for a,b in((.4,5),(5,15),(15,24),(24,40),(40,60)):m=(G>=a)&(G<b);print('inner period %.1f-%.1f d: %.1f%% still possible'%(a,b,100*ok[m].mean()),'' if ok[m].mean() in(0,1) else 'around '+', '.join('%.2f'%x for x in G[m&ok][::max(1,int((m&ok).sum()/8))]))
# longest stable inner period (Mardling and Aarseth 2001)
for M2 in(1.,1.3):
    M1=1.06;Pout=1031.24/365.25;aout=((M1+M2)*Pout**2)**(1/3)
    for e in(.645,.70):q=M1/M2;ain=aout*(1-e)/(2.8*((1+q)*(1+e)/np.sqrt(1-e))**.4);print('companion %.1f Suns, e %.3f: outer orbit %.2f au, inner orbit below %.3f au, inner period below %.1f d'%(M2,e,aout,ain,365.25*np.sqrt(ain**3/M2)))
