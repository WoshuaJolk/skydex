"""rebuilt.py: the cluster model of Furtak and others 2024 rebuilt from its printed parameters (tables 2 and 3): four smooth halos, five big and 14 other galaxies. The other 480 galaxies are not in the paper's print and are left out."""
import numpy as np; from astropy.cosmology import FlatLambdaCDM
C=FlatLambdaCDM(H0=70,Om0=.3); ZL=.43; KPC=float(C.kpc_proper_per_arcmin(ZL).value)/60; C0=(90.0340448,-20.1358); cd=np.cos(np.radians(C0[1])); G4=4*np.pi/(299792.458**2)*206264.806
ratio=lambda z:float(C.angular_diameter_distance(ZL,z)/C.angular_diameter_distance(z))
def pos(h,d):
    h=[float(v) for v in h.split(':')]; d=[float(v) for v in d.split(':')]; return -((15*(h[0]+h[1]/60+h[2]/3600))-C0[0])*3600*cd,(-(abs(d[0])+d[1]/60+d[2]/3600)-C0[1])*3600
HAL=[('06:00:19.47','-20:06:45.42',.819,3.8,742,12),('06:00:16.81','-20:06:55.65',.336,72.7,807,28),('06:00:08.16','-20:08:08.83',.232,-65.6,1203,74),('06:00:10.23','-20:07:02.35',.531,-.7,795,93)]
GAL=[l.split() for l in '''06:00:19.40 -20:06:59.18 490 .375 155
06:00:16.81 -20:06:55.67 427 .335 131
06:00:08.17 -20:08:08.85 406 .237 123
06:00:10.23 -20:07:02.37 341 .057 100
06:00:26.37 -20:04:44.30 477 .367 150
06:00:05.45 -20:08:53.53 183 .165 47
06:00:10.72 -20:07:51.84 68 .073 14
06:00:08.32 -20:07:52.54 184 .166 47
06:00:09.04 -20:08:08.78 116 .113 27
06:00:06.69 -20:08:14.93 265 .225 73
06:00:07.58 -20:08:40.14 233 .202 63
06:00:09.95 -20:07:21.31 97 .098 22
06:00:09.85 -20:08:03.68 216 .190 57
06:00:05.38 -20:08:36.60 222 .194 59
06:00:10.66 -20:06:50.65 220 .193 59
06:00:09.58 -20:07:00.54 392 .311 118
06:00:19.94 -20:06:44.71 293 .244 83
06:00:20.40 -20:06:39.98 119 .115 28
06:00:13.96 -20:07:27.66 214 .173 60'''.split('\n')]
def I05(x,y,rc,e):
    "Kassiola & Kovner 1993: isothermal ellipse with core, long side along x"
    e=max(e,1e-4); q=np.sqrt(e); w=np.sqrt(rc*rc+x*x/(1+e)**2+y*y/(1-e)**2); z=np.log(((1-e)*x/(1+e)+1j*(2*q*w-(1+e)*y/(1-e)))/(x+1j*(2*rc*q-y))); z=-.5j*(1-e*e)/q*z; return z.real,z.imag
def ell(x,y,x0,y0,s,rc,rt,e,t):
    c,n=np.cos(t),np.sin(t); u=(x-x0)*c+(y-y0)*n+1e-7; v=-(x-x0)*n+(y-y0)*c+1e-7; a,b=I05(u,v,rc,e)
    if rt: a2,b2=I05(u,v,rt,e); a,b=a-a2,b-b2
    k=G4*s*s; return k*(a*c-b*n),k*(a*n+b*c)
def default(turn=0.,sign=1): return [dict(x=pos(h,d)[0],y=pos(h,d)[1],s=s,rc=rc/KPC,rt=0,e=e,t=np.radians(sign*t+turn)) for h,d,e,t,s,rc in HAL]+[dict(x=pos(g[0],g[1])[0],y=pos(g[0],g[1])[1],s=float(g[2]),rc=float(g[3])/KPC,rt=float(g[4])/KPC,e=0,t=0) for g in GAL]
def alpha(M,x,y):
    X=Y=0.
    for m in M: a,b=ell(x,y,m['x'],m['y'],m['s'],m['rc'],m['rt'],m['e'],m['t']); X=X+a; Y=Y+b
    return X,Y
def jac(M,x,y,f,h=.02):
    a=alpha(M,x+h,y); b=alpha(M,x-h,y); c=alpha(M,x,y+h); d=alpha(M,x,y-h); xx,yx=(a[0]-b[0])/2/h,(a[1]-b[1])/2/h; xy,yy=(c[0]-d[0])/2/h,(c[1]-d[1])/2/h; return 1-f*xx,-f*xy,-f*yx,1-f*yy
def families():
    "the paper's images of families with a measured distance (families.csv: its table of images, as arcseconds west and north of the main galaxy)"
    import csv; o={}
    for q in csv.DictReader(open('families.csv')): o.setdefault(int(q['family']),(float(q['redshift']),[]))[1].append((float(q['west_arcsec']),float(q['north_arcsec'])))
    return {k:(z,np.array(p)) for k,(z,p) in o.items()}
def resid(M,F):
    "distance of each image from where the model puts it (arcsec, linear): inverse matrix times the offset of the source place"
    R={}
    for k,(z,P) in F.items():
        f=ratio(z); a=alpha(M,P[:,0],P[:,1]); B=P-f*np.c_[a]; J=jac(M,P[:,0],P[:,1],f); det=J[0]*J[3]-J[1]*J[2]; b=B.mean(0); d=B-b; q=np.sqrt(np.abs(1/det)); R[k]=(d*np.minimum(q,8)[:,None])
    return R
SN=(-(90.035729-C0[0])*3600*cd,(-20.149158-C0[1])*3600)
if __name__=='__main__':
    F=families(); print(len(F),'families with measured distance,',sum(len(p) for _,p in F.values()),'images; kpc per arcsec',round(KPC,3))
    for sign in(1,-1):
        for turn in(0,90):
            M=default(turn,sign); R=resid(M,F); r=np.concatenate([np.hypot(*v.T) for v in R.values()]); J=jac(M,*SN,ratio(2.9)); print('angle sign',sign,'turn',turn,'median miss %.2f rms %.2f arcsec'%(np.median(r),np.sqrt((r**2).mean())),'magnification at the explosion (z 2.9): %.2f'%(1/(J[0]*J[3]-J[1]*J[2])))
