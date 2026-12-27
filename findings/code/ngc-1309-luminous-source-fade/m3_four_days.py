# Measurement 3: change from 8 to 12 February 2019 against neighbours
# is the 0.2 mag brightening 8 to 12 Feb 2019 real? compare with neighbours of similar flux, same images
exec(open('m3_hubble_apertures.py').read().split("B=rd(")[0])
def tie(d,bx,T,pb):
    p=peaks(d); a=np.c_[sky(d,p[:,0],p[:,1])]; D=(bx[pb[:,2].argsort()[::-1][:150]][:,None]-a[p[:,2].argsort()[::-1][:150]][None]).reshape(-1,2); D=D[(np.abs(D)<0.6).all(1)]; H,xe,ye=np.histogram2d(*D.T,bins=60,range=[[-.6,.6]]*2); H=nd.gaussian_filter(H,1); k=np.unravel_index(H.argmax(),H.shape); s=np.array([xe[k[0]]+.01,ye[k[1]]+.01])
    for rr in (0.08,0.04,0.04): q,n=T.query(a+s); g=q<rr; s=s+np.median(bx[n[g]]-(a[g]+s),0)
    return s
B=rd('hst_15205_02_acs_wfc_f814w_jdjx02'); pb=peaks(B); bx=np.c_[sky(B,pb[:,0],pb[:,1])]; T=cKDTree(bx); k0=np.hypot(*bx.T).argmin(); iso=np.array([len(z)==1 for z in T.query_ball_point(bx,0.3)])
def cenflux(d,p0,s,r=0.2):
    x,y=map(float,d['w'].wcs_world2pix(RA+(p0[0]-s[0])/3600/np.cos(np.radians(DEC)),DEC+(p0[1]-s[1])/3600,0)); i,j=int(round(y)),int(round(x)); S=d['s']; h=3
    if min(i,j)<20 or i>S.shape[0]-20 or j>S.shape[1]-20: return np.nan
    v=S[i-h:i+h+1,j-h:j+h+1]-np.median(S[i-12:i+13,j-12:j+13]); v=np.clip(v,0,None); Y,X=np.mgrid[i-h:i+h+1,j-h:j+h+1]
    if v.sum()>0 and np.hypot((v*X).sum()/v.sum()-x,(v*Y).sum()/v.sum()-y)<1.5: x,y=(v*X).sum()/v.sum(),(v*Y).sum()/v.sum()
    return ap(d,x,y,r,0.4,0.7)
for f in ('F435W','F555W','F814W'):
    for r in (0.15,0.25):
        M=[]
        for k in (1,2,3,4):
            d=rd(f'hst_15205_0{k}_acs_wfc_{f.lower()}_jdjx0{k}'); s=tie(d,bx,T,pb); M.append([cenflux(d,p,s,r) for p in bx])
        M=np.array(M); fl=np.median(M,0); m=-2.5*np.log10(np.maximum(M,1e-6)); sel=iso&(fl>0.35*fl[k0])&(np.arange(len(bx))!=k0)&np.isfinite(m).all(0); z=np.median(m[:,sel]-np.median(m[:,sel],0),1); m=m-z[:,None]; g=m-np.median(m,0); d41=(m[3]-m[0]); o=np.where(sel)[0]
        print(f,'r',r,'star, visits 1-4 minus median',g[:,k0].round(3),'; visit4-visit1',d41[k0].round(3),'| neighbours n',sel.sum(),'visit4-visit1 values',np.sort(d41[sel]).round(2))
