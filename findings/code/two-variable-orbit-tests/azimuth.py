"""Deterministic phase control for cluster encounters in an axisymmetric potential."""
import numpy as np
import control as m
from sensitivity import distances


def scan(fine=False):
    nom = m.self_check_and_nominal()
    d = np.where(m.SP_USE_INV,1/m.SP_MEAN[:,0],m.SP_DFIX)
    x,v=m.states_all(d,m.SP_MEAN[:,1],m.SP_MEAN[:,2],m.SP_RV,m.CD,m.CPMA,m.CPMD,m.CRV)
    out=[]
    step=.125 if fine else .5
    for angle in np.arange(step/2,360,step):
        theta=np.deg2rad(angle)
        c,s=np.cos(theta),np.sin(theta)
        rot=np.array([[c,-s],[s,c]])
        xx=x.copy()
        vv=v.copy()
        xx[m.NS:,:2]=x[m.NS:,:2]@rot.T
        vv[m.NS:,:2]=v[m.NS:,:2]@rot.T
        p,_=distances(xx,vv,-.1/m.CONV,1000,0,m.NS)
        out.append([angle,p.min(),p[m.i4514,m.im4]])
    out=np.array(out)
    for cut in [nom['m4_nominal_pc'],50.,100.]:
        print(cut,(out[:,1:]<=cut).sum(axis=0))
    print('median',np.median(out[:,1:],axis=0))
    np.savetxt(m.HERE/('azimuth_fine.csv' if fine else 'azimuth.csv'),out,delimiter=',',comments='',header='deg,min_any_pair_pc,min_4514_M4_pc',fmt='%.6f')


if __name__=='__main__':
    import sys
    scan("--fine" in sys.argv)

