"""Strict comparison of the brighter GO 7700 objects with every published object of the 2023 survey (GO 1568, doi 10.11570/26.0008).
One bound orbit (6 parameters; Sun and giant planets; JWST position from JPL; light time) is fitted to our 2026 positions and the published 2023 positions and rates.
Errors: 0.010 arcsec per position on both sides (the scatter of our own three-epoch fits is 0.005 at most), published rate errors plus 0.05 arcsec/day.
Controls: JPB16 moved to random places. usage: known_strict.py out.json"""
import sys; sys.path.insert(0,"."); import json,csv,numpy as np,orbit as o; from scipy.optimize import least_squares; from concurrent.futures import ProcessPoolExecutor; from astropy.io import fits
SP,SRF=.010,.05; K=np.array([1e-3,1e-3,1e-3,1e-6,1e-6,1e-6]); R=o.Ref("ref"); TT=69.184/86400
def load():
    P={}
    for r in csv.DictReader(open("pos_t13.csv")): P.setdefault(r["id"],[]).append((float(r["mjd_utc"]),float(r["ra_deg"]),float(r["dec_deg"])))
    P["mover 1"]=[(61234.10554,210.943401,-11.563787),(61236.35689,210.941768,-11.561374)]; P["mover 2"]=[(61236.35689,210.983750,-11.524929),(61237.93799,210.982955,-11.525550)]
    D=fits.open("jwstpb_tracks.fits")[1].data; B=basis2(209.4,-10.87); J={}
    for r in D:
        u,v=np.array(r["uv"])/206264.806; w=B[0]+u*B[1]+v*B[2]; w/=np.linalg.norm(w); c=np.sqrt(np.diag(np.array(r["uvcov"]).reshape(4,4)))
        J.setdefault(str(r["orbit"]),[]).append((float(r["tdb0"])-TT,float(np.degrees(np.arctan2(w[1],w[0]))%360),float(np.degrees(np.arcsin(w[2]))),float(r["rate"][0]),float(r["rate"][1]),float(c[2]),float(c[3]),float(r["mag"])))
    return P,J
def basis2(ra,de):
    a,d=np.radians((ra,de)); return np.array([np.cos(d)*np.cos(a),np.cos(d)*np.sin(a),np.sin(d)]),np.array([-np.sin(a),np.cos(a),0]),np.array([-np.sin(d)*np.cos(a),-np.sin(d)*np.sin(a),np.cos(d)])
def fit(a):
    nm,v,jp,w,(dra,dde)=a; v=np.array(v); w=np.array(w,float); w[:,1]+=dra/3600/np.cos(np.radians(10.87)); w[:,2]+=dde/3600; n,m=len(v),len(w); h=.05
    B=o.basis(v[:,1].mean(),v[:,2].mean()); t=np.r_[v[:,0],w[:,0],w[:,0]-h,w[:,0]+h]; ob=R.roman(t); xy=o.tan(np.r_[v[:,1],w[:,1]],np.r_[v[:,2],w[:,2]],B); U=basis2(209.4,-10.87); best=None
    def uv(ra,de):
        a_,d_=np.radians(ra),np.radians(de); s=np.c_[np.cos(d_)*np.cos(a_),np.cos(d_)*np.sin(a_),np.sin(d_)]; z=s@U[0]; return np.c_[s@U[1]/z,s@U[2]/z]*206264.806
    def res(z,full=False):
        p=z*K; q=o.path(p,B,t,ob,R)[0]; r=xy-q[:n+m]; g=uv(*o.sky(q[n+m:],B)); rr=((g[m:]-g[:m])/(2*h)-w[:,3:5])/np.hypot(w[:,5:7],SRF); E=(p[3]**2+p[4]**2+p[5]**2)/(2*o.MTOT*abs(p[2])**3); x=np.r_[(r/SP).ravel(),rr.ravel(),max(0,E-1)*1e3]
        return (x,r,rr) if full else x
    for d,f in ((44,0),(44,.6),(44,-.6)):
        g=1/d; p0=np.array([xy[0,0]/o.AS,xy[0,1]/o.AS,g,0,0,f*np.sqrt(2*o.MTOT*g)*g]); p0[3:5]=(xy[n]-xy[0])/o.AS/(t[n]-t[0])
        try: q=least_squares(res,p0/K,x_scale="jac",max_nfev=60)
        except Exception: continue
        if best is None or 2*q.cost<best[0]: best=(2*q.cost,q.x)
    x,r,rr=res(best[1],True); p=best[1]*K; X,V=o.state(p[None],B); rad=np.linalg.norm(X); en=(V**2).sum()/2-o.MTOT/rad; a_=-o.MTOT/2/en; L=np.cross(X,V); e=float(np.sqrt(max(0,1-(L**2).sum()/o.MTOT/a_)))
    return dict(object=nm,known=jp,shift=[round(dra,1),round(dde,1)],chi2=round(float(best[0]),2),dof=2*n+4*m-6,max_miss_arcsec=round(float(np.abs(r).max()),4),max_rate_sigma=round(float(np.abs(rr).max()),2),a=round(float(a_),2),e=round(e,3),dist=round(float(1/p[2]),2),residuals_mas=(r*1000).round(1).tolist())
if __name__=="__main__":
    P,J=load(); T=[(n,P[n],j,J[j],(0,0)) for n in ("T1-1","T3-1","T3-2","mover 1","mover 2") for j in sorted(J)]; rng=np.random.default_rng(20261231)
    c=J["JPB16"][0]; S=[]
    for i in range(100): r=rng.uniform(20,120); h=rng.uniform(0,2*np.pi); S.append(("T1-1",P["T1-1"],"JPB16",J["JPB16"],(r*np.cos(h),r*np.sin(h))))
    for i in range(100): S.append(("T1-1",P["T1-1"],"JPB16",J["JPB16"],((rng.uniform(209.20,209.58)-c[1])*np.cos(np.radians(10.87))*3600,(rng.uniform(-11.0,-10.73)-c[2])*3600)))
    with ProcessPoolExecutor(7) as ex: X=list(ex.map(fit,T+S,chunksize=4))
    out=dict(position_error_arcsec=SP,pairs=X[:len(T)],near_shifts=X[len(T):len(T)+100],field_shifts=X[len(T)+100:]); json.dump(out,open(sys.argv[1],"w"),indent=0)
    for n in ("T1-1","T3-1","T3-2","mover 1","mover 2"):
        z=sorted([x for x in out["pairs"] if x["object"]==n],key=lambda x:x["chi2"]/x["dof"])[:5]; print(n,[(x["known"],x["chi2"],x["dof"],x["max_miss_arcsec"],x["a"],x["e"]) for x in z])
        print("   ",[(x["known"],x["chi2"],x["dof"],x["max_miss_arcsec"]) for x in out["pairs"] if x["object"]==n and x["known"] in("JPB16","JPB33","JPB40")])
    for k in ("near_shifts","field_shifts"): c=np.sort([x["chi2"] for x in out[k]]); print(k,"lowest",c[:6],"below 30:",(c<30).sum())
