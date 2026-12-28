from delay import *
from multiprocessing import Pool
def job(a):
    s,dO=a;i1=np.radians(84. if s>0 else 96.);x=fit(i1,np.radians(dO));p=x[3];return s,dO,x[0],x[1],x[2],mut(p[4],p[5],p[11]),p
if __name__=='__main__':
    # masses and outer orbit frozen at the spectra + Gaia values: only the pair's clock and tiny eccentricity free
    for s in(84.,96.):x=fit(np.radians(s),0.,free_o=False,depth=False);print('frozen, aligned nodes, tilt %.0f: times chi2 %.1f (44 times, 5 free) mutual tilt %.1f'%(s,x[0],mut(x[3][4],0)),x[3][:5])
    with Pool(9) as P_:R=P_.map(job,[(s,d) for s in(1,-1) for d in(-180,-150,-120,-90,-60,-40,-25,-15,-8,-4,0,4,8,15,25,40,60,90,120,150)],1)
    print('side node  times depth prior mutual  m3  e_pair')
    for r in R:print('%2d %5d %7.1f %6.1f %6.1f %6.1f %.3f %.4f tilt %.2f'%(r[0],r[1],r[2],r[3],r[4],r[5],r[6][6],np.hypot(r[6][1],r[6][2]),np.degrees(r[6][4])))
    import pickle;pickle.dump(R,open('grid.pkl','wb'))
