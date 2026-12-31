"""Orbit of 2023 BD23 (JPB16) from the 2023 positions and rates and our three July 2026 positions (T1-1). Errors from the fit with 0.010 arcsec per position, by 4,000 draws."""
import sys; sys.path.insert(0,"."); import json,numpy as np,orbit as o,known_strict as k; from scipy.optimize import least_squares
P,J=k.load(); v=np.array(P["T1-1"]); 
def orbit_with_cov(use26=True):
    w=np.array(J["JPB16"],float); n,m=len(v),len(w); h=.05; B=o.basis(v[:,1].mean(),v[:,2].mean()); t=np.r_[v[:,0],w[:,0],w[:,0]-h,w[:,0]+h]; ob=o.Ref("ref").roman(t); xy=o.tan(np.r_[v[:,1],w[:,1]],np.r_[v[:,2],w[:,2]],B); U=k.basis2(209.4,-10.87)
    def uv(ra,de):
        a_,d_=np.radians(ra),np.radians(de); s=np.c_[np.cos(d_)*np.cos(a_),np.cos(d_)*np.sin(a_),np.sin(d_)]; z=s@U[0]; return np.c_[s@U[1]/z,s@U[2]/z]*206264.806
    def res(z):
        q=o.path(z*k.K,B,t,ob,k.R)[0]; g=uv(*o.sky(q[n+m:],B)); return np.r_[((xy-q[:n+m])/k.SP).ravel(),(((g[m:]-g[:m])/(2*h)-w[:,3:5])/np.hypot(w[:,5:7],k.SRF)).ravel()]
    g=1/42.6; p0=np.array([xy[0,0]/o.AS,xy[0,1]/o.AS,g,0,0,0.]); p0[3:5]=(xy[n]-xy[0])/o.AS/(t[n]-t[0]); q=least_squares(res,p0/k.K,x_scale="jac"); C=np.linalg.inv(q.jac.T@q.jac); return q,C,B
def el(p,B):
    X,V=o.state(p,B); r=np.linalg.norm(X,axis=1); en=(V**2).sum(1)/2-o.MTOT/r; a=-o.MTOT/2/en; L=np.cross(X,V); e=np.sqrt(np.clip(1-(L**2).sum(1)/o.MTOT/a,0,None)); eps=np.radians(23.43928); ez=np.array([0,-np.sin(eps),np.cos(eps)]); i=np.degrees(np.arccos(L@ez/np.linalg.norm(L,axis=1))); return np.c_[a,e,i,a*(1-e),r]
q,C,B=orbit_with_cov(); S=np.random.default_rng(3).multivariate_normal(q.x,C,4000)*k.K; E=el(S,B); b=el((q.x*k.K)[None],B)[0]; X,V=o.state((q.x*k.K)[None],B)
print("chi2 %.2f"%(2*q.cost)); out={n:[round(float(b[i]),5),round(float(E[:,i].std()),5)] for i,n in enumerate(("a","e","i","q","r"))}; print(out,"T0 MJD TDB",o.T0); out.update(epoch_mjd_tdb=o.T0,state_au_auday=[*map(float,X[0]),*map(float,V[0])],chi2=round(2*q.cost,2),dof=12,max_miss_mas=round(max(abs(q.fun[:12]))*10,2)); json.dump(out,open("bd23.json","w"),indent=1)
# results.json of the main page, findings/code/jwst-7700-tiles-t1-t3/
L=json.load(open("results.json"))["links"]; print("fit rms per link (arcsec):",{l["id"]:round(l["rms"],4) for l in L})
