# summary and weight of each period
import numpy as np,glob
A=[np.load(f) for f in sorted(glob.glob('shape_*.npy'))]
for a in A: print('chain: p',np.round(np.percentile(a[:,0],[16,50,84]),4),'b',np.round(np.percentile(a[:,1],[16,50,84]),2),'T14 h',np.round(np.percentile(48*np.sqrt((1+a[:,0])**2-a[:,1]**2)/a[:,2],[16,50,84]),2))
a=np.concatenate(A); print('radius %.2f +- %.2f Earths'%(np.median(a[:,0])*1.08458*109.2,a[:,0].std()*1.08458*109.2),'limit',np.round(np.percentile(a[:,0]*1.08458*109.2,[2.5,97.5]),2)); print('mid times (offset from the entry, min)',[(round(np.median(a[:,k])*1440,1),round(a[:,k].std()*1440,1)) for k in(3,4,5)])
import sys; SC=float(sys.argv[1]) if len(sys.argv)>1 else 1.; print('transit made longer by',SC); R=np.random.default_rng(3); n=len(a); v=a[:,2]/SC; rho=1.16/1.08458**3*np.exp(R.normal(0,.15,n)); lw=[]
h=np.histogram(np.log(v),60,density=True); f=lambda x:np.interp(x,.5*(h[1][1:]+h[1][:-1]),h[0],0,0)
for k in range(1,19):
    P=739.1229/k; vc=2*np.pi/P*4.2063*(P*P*rho)**(1/3)  # a/R=4.2063 (rho P^2)^(1/3), star radii per day
    e=R.beta(.867,3.03,n); w=R.uniform(0,2*np.pi,n); g=(1+e*np.sin(w))/np.sqrt(1-e*e); tp=(1+e*np.sin(w))/(1-e*e)*1. # transit probability grows the same way
    lw.append((k,P,np.median(vc),f(np.log(vc)).mean(),(f(np.log(vc*g))*tp).mean()/P**(2/3)))
s0=sum(x[3] for x in lw); s1=sum(x[4] for x in lw)
for k,P,vc,c,e in lw: print('k %2d P %6.1f speed of a round orbit %.2f R*/d | weight round %.3f | with usual eccentricities and transit chance %.3f'%(k,P,vc,c/s0,e/s1))
print('measured speed',np.round(np.percentile(v,[2.5,16,50,84,97.5]),2))
