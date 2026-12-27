# Measurement 3: the source of October 2025 (position, width, light against blank places)
# own check of the 2025 leftover: centroid against 2019 (F814W), stacked aperture significance with random blank places and with planted stars (F555W, F814W, F435W), F275W 2022 limit
exec(open('m3_four_days.py').read().split("def cenflux")[0])
star=bx[k0]; rng=np.random.default_rng(3)
def cen(d,p0,s):
    x,y=map(float,d['w'].wcs_world2pix(RA+(p0[0]-s[0])/3600/np.cos(np.radians(DEC)),DEC+(p0[1]-s[1])/3600,0)); i,j=int(round(y)),int(round(x)); S=d['s']; h=3
    if min(i,j)<20 or i>S.shape[0]-20 or j>S.shape[1]-20: return (np.nan,)*3
    v=S[i-h:i+h+1,j-h:j+h+1]; Y,X=np.mgrid[i-h:i+h+1,j-h:j+h+1]; b=np.median(S[i-12:i+13,j-12:j+13])
    m=lambda p:p[0]*np.exp(-((X-p[1])**2+(Y-p[2])**2)/2/p[3]**2)+p[4]; r=op.least_squares(lambda p:(m(p)-v).ravel(),[v.max()-b,x,y,1.,b]); p=r.x
    if np.hypot(p[1]-x,p[2]-y)>1.8 or p[0]<=0: return (np.nan,)*3
    a,c=sky(d,p[1],p[2]); return a+s[0],c+s[1],abs(p[3])*2.355*d['px']
G={}
for y,L in dict(y2005=['hst_10497_%02d_acs_wfc_f814w_j9cb%02d'%(k,k) for k in (1,3,7,10,12)],y2019=[f'hst_15205_0{k}_acs_wfc_f814w_jdjx0{k}' for k in (1,2,3,4)],y2025=[f'hst_17907_0{k}_acs_wfc_f814w_jfjg0{k}' for k in (1,2,3,4,5)]).items():
    out=[]
    for o in L:
        d=rd(o); s=tie(d,bx,T,pb); C=np.array([cen(d,p,s) for p in bx]); out.append(C)
    G[y]=np.array(out)
ref=np.nanmedian(G['y2019'],0); nb=iso&(pb[:,2]>np.percentile(pb[:,2],60))&(np.arange(len(bx))!=k0)&(np.hypot(*(bx-star).T)<8)
for y,C in G.items():
    D=C[:,:,:2]-ref[:,:2]; D=D-np.nanmedian(D[:,nb],1)[:,None]; m=np.nanmean(D,0); sc=1.48*np.nanmedian(np.abs(m[nb]),0); print(y,'star shift against 2019 (mas)',(1e3*m[k0]).round(1),'visit scatter/sqrt(n)',(1e3*np.nanstd(D[:,k0],0)/len(D)**.5).round(1),'neighbour scatter of the same mean',(1e3*sc).round(1),'n',nb.sum(),'| FWHM star',np.nanmean(C[:,k0,2]).round(4),'neighbours',np.nanmedian(C[:,nb,2]).round(4),'+-',np.nanstd(np.nanmean(C[:,nb,2],0)).round(4))
EE={'F435W':.83,'F555W':.84,'F814W':.81,'F275W':.80}
for f,L in (('F555W',[f'hst_17907_0{k}_acs_wfc_f555w_jfjg0{k}' for k in (1,2,3,4,5)]),('F435W',[f'hst_17907_0{k}_acs_wfc_f435w_jfjg0{k}' for k in (1,2,3,4)]),('F814W',[f'hst_17907_0{k}_acs_wfc_f814w_jfjg0{k}' for k in (1,2,3,4,5)]),('F275W',['hst_16741_3t_wfc3_uvis_f275w_iepo3t'])):
    P=star+np.c_[rng.uniform(-4,4,2500),rng.uniform(-4,4,2500)]; dd=np.min(np.hypot(P[:,None,0]-bx[None,:,0],P[:,None,1]-bx[None,:,1]),1); P=P[(dd>0.25)&(np.hypot(*(P-star).T)>.4)]; V=[];S=[]
    for o in L:
        d=rd(o)
        s=tie(d,bx,T,pb) if f!='F275W' else np.array([-0.031,-0.004])
        at=lambda p:tuple(map(float,d['w'].wcs_world2pix(RA+(p[0]-s[0])/3600/np.cos(np.radians(DEC)),DEC+(p[1]-s[1])/3600,0)))
        S.append(ap(d,*at(star))); V.append([ap(d,*at(p)) for p in P])
    S=np.array(S);V=np.median(np.array(V),0) if len(S)>2 else np.mean(V,0); v=np.median(S) if len(S)>2 else S.mean(); V=V[np.isfinite(V)]; m=np.median(V); lo=m-np.percentile(V,15.87); hi=np.percentile(V,84.13)-m; mg=lambda z:23.9-2.5*np.log10(z/EE[f]) if z>0 else 99
    print(f,'visits',S.round(4),'median',v.round(4),'blank places n',len(V),'median',m.round(4),'scatter low/high',lo.round(4),hi.round(4),'share as bright',np.mean(V>=v).round(3),'total AB',round(mg(v-m),2),'3 sigma limit (high side)',round(mg(3*hi),2),'95% limit',round(mg(max(v-m,0)+1.64*hi),2))
