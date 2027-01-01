import numpy as np,warnings; warnings.filterwarnings('ignore')
from scipy.optimize import least_squares
A=np.load('work/all.npz'); rng=np.random.default_rng(1)
yy,xx=np.mgrid[:180,:180]; E=89.5-xx; Nn=yy-89.5
S={'J1351':[(1,-1),(-3,6)],'J2320':[(-0.5,.5),(7,1),(11,7)]}
def fit(s,n):
    G=S[n]; s=np.nan_to_num(s); m=np.hypot(E-G[0][0],Nn-G[0][1])<7
    if n=='J1351': m&=Nn<5
    else: m|=np.hypot(E-7,Nn-1)<4
    f=lambda p:sum(p[3*i+2]*np.exp(-((E[m]-p[3*i])**2+(Nn[m]-p[3*i+1])**2)/2/2.75**2) for i in range(len(G)))+p[-1]-s[m]
    p0=[v for q in G for v in(q[0],q[1],100)]+[0]; lo=[v for q in G for v in(q[0]-4,q[1]-4,0)]+[-200]; hi=[v for q in G for v in(q[0]+4,q[1]+4,9e4)]+[200]
    return least_squares(f,p0,bounds=(lo,hi)).x[:2]
def stars(s): # isolated brightish sources, centroid
    s=np.nan_to_num(s); return s
def cen(s,e,n):
    m=np.hypot(E-e,Nn-n)<5; w=np.clip(np.nan_to_num(s)[m],0,None); return np.array([(w*E[m]).sum()/w.sum(),(w*Nn[m]).sum()/w.sum()])
from scipy.ndimage import maximum_filter
for n in S:
    a,b=A[f'{n}_2010_w2'],A[f'{n}_2024_w2']; ma,mb=np.nanmedian(a,0),np.nanmedian(b,0)
    pk=np.argwhere((np.nan_to_num(ma)==maximum_filter(np.nan_to_num(ma),15))&(ma>200)&(ma<8000)); pk=[(89.5-x,y-89.5) for y,x in pk if 8<x<172 and 8<y<172 and np.hypot(89.5-x,y-89.5)>12]
    c=np.array([cen(mb,*q)-cen(ma,*q) for q in pk]); off=np.median(c,0); print(n,'control stars',len(c),'median shift E,N',off.round(2),'scatter',(1.48*np.median(abs(c-off),0)).round(2))
    d=fit(mb,n)-fit(ma,n); B=np.array([fit(np.nanmedian(b[rng.integers(0,len(b),len(b))],0),n)-fit(np.nanmedian(a[rng.integers(0,len(a),len(a))],0),n) for _ in range(60)])
    print(n,'target shift',d.round(2),'boot sd',B.std(0).round(2),'mad',(1.48*np.median(abs(B-np.median(B,0)),0)).round(2),'minus frame',(d-off).round(2),'per yr',((d-off)/13.97).round(3))
