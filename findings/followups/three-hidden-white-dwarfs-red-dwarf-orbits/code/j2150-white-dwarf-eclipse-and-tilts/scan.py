# fine timing scan round the two expected moments, and the same scan at every other orbit phase; both dip lengths
import sys
from ecl import *
def run(a):
    n,ph,b,which,deg=a; o=O[n]; G=geo(n,o); T=[x for x in data(n) if which is None or x[0]==which]; m,e,k=meas(T,o['P'],o['Ta']+ph*o['P'],G['dur'],G['a']/G['R'],b,prof,deg=deg); return ph,b,which,deg,m*1e6,e*1e6,k
if __name__=='__main__':
    from concurrent.futures import ProcessPoolExecutor as E
    with E(9) as ex:
        for n in('J0037','J0925'):
            P=O[n]['P']; st=4/1440/P; ph=np.arange(0,1,st); R=list(ex.map(run,[(n,p,0.,None,3) for p in ph],chunksize=8)); r=np.array([x[4:6] for x in R]); z=r[:,0]/r[:,1]; np.savetxt(f'scan_{n}.csv',np.c_[ph,r],delimiter=',',header='phase,dip_ppm,error_ppm',comments='',fmt='%.5f')
            print(n,'phase steps',len(ph),'scatter of dip %.0f ppm, median error %.0f; largest z %.1f at phase %.3f, most negative %.1f'%(r[:,0].std(),np.median(r[:,1]),z.max(),ph[z.argmax()],z.min()))
            for nm,c in(('transit',.25),('eclipse',.75)):
                w=abs(ph-c)*P*1440<=20; i=np.where(w)[0]; j=i[z[i].argmax()]; print('  %s: best in +-20 min: %.0f +- %.0f ppm at %+.0f min'%(nm,r[j,0],r[j,1],(ph[j]-c)*P*1440)); W=int(20/4); mx=np.array([r[np.arange(q-W,q+W+1)%len(ph),0].max() for q in range(len(ph))]); print('   share of all +-20 min windows with a dip as deep: %.2f'%np.mean(mx>=r[j,0]),'; dips every 4 min:',np.round(r[i,0]).astype(int).tolist())
        for a,x in zip(*(lambda L:(L,list(ex.map(run,L))))([('J0037',p,0.,s,d) for p in(.25,.75) for s in(3,30,None) for d in(2,3,4)])): print(a[0],'phase',a[1],'sector',a[3],'poly',a[4],'dip %.0f +- %.0f ppm, %d orbits'%x[4:])
