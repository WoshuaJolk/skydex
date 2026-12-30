"""Slit check: absorption by the Earth's air (B band 6867-6944 A) in the star's own light. Shift of each night against the lamp scale; night to night."""
import csv,numpy as np
from scipy.interpolate import CubicSpline
C=299792.458; Z=np.load('spec.npz'); R=list(csv.DictReader(open('frames_ha.csv')))
def stack(keys,lo,hi,bary=False,dv=5.):
    g=np.arange(np.log(lo),np.log(hi),dv/C); N=0;D=0
    for r in keys:
        k=r['key']; w=np.log(Z[k+'_w'])+(float(r['bary'])/C if bary else 0); f,e=Z[k+'_f'],Z[k+'_e']; m=np.median(f[(Z[k+'_w']>lo)&(Z[k+'_w']<hi)]); y=np.interp(g,w,f/m); v=np.interp(g,w,(e/m)**2); N=N+y/v; D=D+1/v
    return g,N/D,1/np.sqrt(D)
def hp(y,n): p=np.pad(y,n,'edge'); return y/np.convolve(p,np.ones(2*n+1)/(2*n+1),'valid')
def shift(ya,yb,ea,eb,g,V=np.arange(-150,151,1.),nb=4,edge=40):
    """velocity of b against a, with free smooth ratio"""
    S=CubicSpline(g,ya); k=slice(edge,-edge); x=np.linspace(-1,1,len(g))[k]; c2=[]
    for v in V: T=S(g-v/C)[k]; A=np.c_[tuple(T*x**i for i in range(nb+1))]; W=1/np.hypot(ea,eb)[k]; c=np.linalg.lstsq(A*W[:,None],yb[k]*W,rcond=None)[0]; c2.append((((A@c-yb[k])*W)**2).sum())
    c2=np.array(c2); i=c2.argmin(); i=min(max(i,3),len(V)-4); q=np.polyfit(V[i-3:i+4],c2[i-3:i+4],2); return -q[1]/2/q[0],np.sqrt(1/q[0]),c2.min()/(len(x)-nb-2)
if __name__=='__main__':
    a=[r for r in R if r['night']=='Nov06']; b=[r for r in R if r['night']=='Nov13' and r['who']=='wd']; c=[r for r in R if r['who']=='cool']
    for nm,lo,hi in(('B band',6860,6960),('red water+B',6860,7050)):
        g,ya,ea=stack(a,lo,hi); 
        for n,q in(('white dwarf Nov 13',b),('cool star Nov 13',c)): _,yb,eb=stack(q,lo,hi); print(nm,n,'against white dwarf Nov 6: shift %.1f ± %.1f km/s, chi2/n %.1f'%shift(ya,yb,ea,eb,g))
        _,yc,ec=stack(c,lo,hi)
        print('   per part, white dwarf against the cool star: Nov 6',[round(float(shift(yc,stack(a[i:i+3],lo,hi)[1],ec,stack(a[i:i+3],lo,hi)[2],g)[0]),1) for i in(0,3,6)],' Nov 13',[round(float(shift(yc,stack(b[i:i+7],lo,hi)[1],ec,stack(b[i:i+7],lo,hi)[2],g)[0]),1) for i in(0,7,14,21)])
