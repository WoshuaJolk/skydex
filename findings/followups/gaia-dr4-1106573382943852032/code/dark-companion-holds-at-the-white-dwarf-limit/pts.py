"""Points of the plot: cost against companion mass, from speeds + sky and from the sky alone"""
import csv
from joint import *
if __name__=='__main__':
    x=np.load('x.npy');M=np.arange(1.1,1.721,.02)
    with Pool(9) as p:
        for n,f in(('joint',1.),('sky',1e4)):
            d=getd();d['jv']=2.38;d['sv']=d['sv']*f;c,y=fitl(d,[x]);Z=[v[0]-c for v in p.map(L,[((d,[y]),dict(fix=m)) for m in M],chunksize=2)];csv.writer(open(f'pts_{n}.csv','w')).writerows([('mass','cost')]+[(round(m,2),round(z,2)) for m,z in zip(M,Z)]);print(n,round(y[6],3),np.round(Z,1).tolist())
