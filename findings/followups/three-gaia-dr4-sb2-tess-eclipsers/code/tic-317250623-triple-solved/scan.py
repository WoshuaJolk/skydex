import joint
from joint import *
from multiprocessing import Pool
def job(a):
    i1,dO,er=a;joint.EC=er;p=start(i1,dO);best=None
    # clock and shape first, then everything
    x=fit(p,[3,4,5,6],15);x=fit(x[1],[2,3,4,5,6,7,8,15,16,17],15);x=fit(x[1],None,35);return a,x[0],x[1],resid(x[1],parts=True)
if __name__=='__main__':
    er=int(sys.argv[1]);J=[(i,d,er) for i in(87.8,92.2) for d in(-120,-75,-40,-15,0,15,40,75,120,165,180,195)]
    with Pool(10) as q:R=q.map(job,J,1)
    for a,c,p,s in sorted(R,key=lambda r:r[1])[:16]:print(a,'%.1f'%c,s,'mutual %.1f node %.1f tilt %.2f m %.3f %.3f %.3f'%(mut(p),np.degrees(p[8]),np.degrees(p[7]),*p[:3]),p[15:].round(3))
    pickle.dump(R,open('scan%d.pkl'%er,'wb'))
