import sys,time; from brute import *
d,T,seed,lim=sys.argv[1],float(sys.argv[2]),int(sys.argv[3]),float(sys.argv[4]); o=Obj(load()[d]); t=time.time(); n=k=0
while time.time()-t<lim: h,_=brute(o,5000,b=4,t1=T+10,seed=1000*seed+n//5000,chunk=5000); n+=5000; k+=int((np.abs(h[:,0]-T)<6).sum()) if len(h) else 0
print(d,n,k)
