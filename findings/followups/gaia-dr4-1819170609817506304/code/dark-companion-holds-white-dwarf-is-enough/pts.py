"""Points of the plot: chi2 cost against the companion mass, dark companion, parallax correction 0.055"""
from joint import *
if __name__=='__main__':
    x=np.load('x.npy');M=np.arange(1.0,1.45,.02)
    for n,sc in(('listed',1.),('scaled',.65)):
        d=getd();d['ja']=.014;d['sv']=d['sv']*sc
        with Pool(4) as p:C=np.array([z[0] for z in p.map(L,[((d,[x]),dict(fix=m)) for m in M])])
        open(f'pts_{n}.csv','w').write('mass,cost\n'+''.join('%.2f,%.1f\n'%v for v in zip(M,C-C.min()) if v[1]<60))
