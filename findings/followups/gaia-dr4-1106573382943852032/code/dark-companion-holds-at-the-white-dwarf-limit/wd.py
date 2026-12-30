"""How heavy must a white dwarf be if a normal dwarf shares the companion's place? And the companion for other masses of the visible star."""
import joint as J
from joint import *
def f(a):W,sc,m1=a;d=getd();d['ja']=0.;d['sv']=d['sv']*sc;x=np.load('x.npy');d['plx']=2.913;J.PR=(m1,.035);return min((fitl(d,[np.r_[x[:6],m,m1]],'wdms' if W else 'dark',None,W or .6) for m in(1.2,1.4,1.6)),key=lambda v:v[0])
if __name__=='__main__':
    Ws=(.6,.7,.8,.85,.9,.95,1.,1.05,1.1,1.2)
    with Pool(9) as p:
        for sc in(1.,):
            b=f((0,sc,.88));print('speed errors x %.2f:'%sc,' '.join('W %.2f + dwarf %.2f: %+.1f;'%(W,z[1][6]-W,z[0]-b[0]) for W,z in zip(Ws,p.map(f,[(W,sc,.88) for W in Ws],chunksize=1))))
        print('visible star: companion',' '.join('%.2f: %.3f;'%(m,z[1][6]) for m,z in zip((.75,.80,.85,.90,.95),p.map(f,[(0,1.,m) for m in(.75,.80,.85,.90,.95)],chunksize=1))))
