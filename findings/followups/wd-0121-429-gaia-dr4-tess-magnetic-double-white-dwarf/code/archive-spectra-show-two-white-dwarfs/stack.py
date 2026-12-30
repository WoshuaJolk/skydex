"""Mean Halpha line of each night, corrected to the solar system barycentre and to the air lines."""
import numpy as np, tell as so, vltv as vv
C=299792.458; X=np.arange(-7000,7001,15.); nn={'6 Nov 2011':('Nov06',.945),'13 Nov 2011':('Nov13',.515),'8 Oct 2024':('2024-10-08',.106),'19 Oct 2025':('2025-10-19',.904),'27 Oct 2025':('2025-10-27',.546)}
T=vv.tell()
def line(n,sel=None,beam='oe'):
    N=0;D=0
    if n.startswith('Nov'): q=[(so.Z,r,0.) for r in so.R if r['night']==n and r['who']=='wd']
    else: q=[(vv.Z,r,T[r['key']]) for r in vv.R if r['night']==n and r['beam'] in beam]
    if sel is not None: q=[a for a in q if sel(a[1])]
    for Z,r,z in q:
        k=r['key'];x=(np.log(Z[k+'_w'])-np.log(6562.8))*C+float(r['bary'])-z;f,e=Z[k+'_f'],Z[k+'_e'];c=((abs(x)>1300)&(abs(x)<3000)); p=np.polyfit(x[c]/3000,f[c],2,w=1/e[c]);y=f/np.polyval(p,x/3000);s=e/np.polyval(p,x/3000); yi=np.interp(X,x,y);v=np.interp(X,x,s**2);N=N+yi/v;D=D+1/v
    return N/D,1/np.sqrt(D)
if __name__=='__main__':
    L={k:line(v[0]) for k,v in nn.items()}; np.savez('lines.npz',X=X,**{k:np.array(v) for k,v in L.items()})
    k=abs(X)<=660
    for n,f in(('8 Oct 2024','a'),('19 Oct 2025','b'),('27 Oct 2025','c')): np.savetxt(f'pts_{f}.csv',np.c_[X[k],L[n][0][k]][::2],delimiter=',',header='v,light',comments='',fmt='%.4f')
