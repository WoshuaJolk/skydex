"""Hide everything after 2023 from the fit, then ask it for 2025 and 2026"""
import fit
from fit import *
fit.EC=EC[EC[:,0]<3300];fit.OFF=[o for o in OFF if o[0]<3300];fit.NR=NR-3*2-4
def run(a):
    fit.T_END=time.time()+45;return fit.go(a)
if __name__=='__main__':
    import multiprocessing as mp
    with mp.Pool(10) as P_:O=P_.map(run,[(s,None) for s in range(7000,7020)],chunksize=1)
    O=sorted(O,key=lambda a:a[0]);pickle.dump(O,open('early.pkl','wb'))
    for c,p,s in O:
        if c>O[0][0]+30:break
        ec,_,_=sim(p,t1=4400.);F,R,f=lights(p);D_,W=depths(ec,R,f);g=lambda T:[(round(float((ec[i,0]-T)*24),1),round(float(D_[i]),1)) for i in [np.argmin(abs(ec[:,0]-T)+99*(ec[:,3]!=1))]][0]
        print(round(c,1),'2025 Jul, Sep (hours off, depth %; seen 5.0, 5.1):',g(3885.46986),g(3929.84207),' 2026 Apr-Jun (seen: none):',g(4173.9),g(4240.4))
