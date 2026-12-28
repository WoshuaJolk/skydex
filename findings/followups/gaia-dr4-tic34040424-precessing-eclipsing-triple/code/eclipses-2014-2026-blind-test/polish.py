from fit import *;import multiprocessing as mp,json
def po(a):
    x,h=a;q=(x-X0)/SC
    for k in range(6):
        r=least_squares(lambda q:res(X0+q*SC,h),q,x_scale='jac',diff_step=1e-6 if k%2 else 1e-5,max_nfev=60,xtol=1e-12,ftol=1e-10,gtol=1e-12);q=r.x
    return 2*r.cost,X0+q*SC
if __name__=='__main__':
    A=np.array([1.0576719861536328,0.34307825438093226,0.1597235411166142,20.833612785768413,.34995,88.89845,233.0201,271.351,-2.3556732895605696,304.8681,.15195,104.9611,233.382,286.872-0,-116.02,1.1309])
    S=[(np.loadtxt('best_1.txt'),.05),(np.loadtxt('best_1.txt'),.025),(A,.05),(A,.025),(np.loadtxt('best_2.txt'),.05),(np.loadtxt('best_3.txt'),.05)]
    print('author vector as is',np.round(res(A,.025),1).tolist())
    with mp.Pool(6) as p:R=p.map(po,S)
    for (c,x),s in zip(R,S):
        r=res(x,s[1]);print('h',s[1],'chi2 %.2f'%c,'Gaia %.1f tp %.1f ts %.1f b %.1f v %.1f'%tuple((q**2).sum() for q in np.split(r,[21,26,31,36])),'b',line(traj(x,T,s[1]),T)[1][:5].round(3),x.round(4).tolist())
    np.savetxt('best.txt',R[0][1] if R[0][0]<R[2][0] else R[2][1])
