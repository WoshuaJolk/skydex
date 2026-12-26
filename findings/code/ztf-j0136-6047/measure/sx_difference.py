"""sx_difference.py: check without any model of the halo: average image of the August passes minus average image of the January pass, both in detector offsets from the bright star.
The halo cancels; everything on the sky appears once positive (August place) and once negative (January place)."""
import glob,pickle,numpy as np,warnings,sys; warnings.simplefilter('ignore')
import pandas as pd; from astropy.io import fits; from astropy.wcs import WCS
T='./'; CAL=T+'cal/'
A,B=24.165252,60.799093; BR,BD=24.178162,60.800512; cd=np.cos(np.radians(B))
g=pd.read_csv(T+'data/gaia90.tsv',sep='\t',comment='#')[2:].apply(pd.to_numeric,errors='coerce').dropna(subset=['RA_ICRS','Gmag']).reset_index(drop=True); k=pd.read_csv(T+'data/tmass.csv')
K=[];cl=[]
for r in g.itertuples():
    s=np.hypot((k.ra-r.RA_ICRS)*cd,k.dec-r.DE_ICRS)*3600; ok=s.min()<1.0 and k.k_cmsig[s.idxmin()]<.12; c=(r.BPmag-r.RPmag) if np.isfinite(r.BPmag) and np.isfinite(r.RPmag) else 1.7; K.append(k.k_m[s.idxmin()] if ok else r.Gmag-(.2+1.45*c)); cl.append(ok)
g['K']=K; g['cl']=cl; g['sb']=np.hypot((g.RA_ICRS-BR)*cd,g.DE_ICRS-BD)*3600; g['st']=np.hypot((g.RA_ICRS-A)*cd,g.DE_ICRS-B)*3600; tg=g.st.idxmin(); bs=g.sb.idxmin(); DROP=[i for i in g.index if ((np.hypot((g.RA_ICRS-g.RA_ICRS[i])*cd,g.DE_ICRS-g.DE_ICRS[i])*3600<1.6)&(g.Gmag<g.Gmag[i])).any()]; print('dropped close fainter companions',len(DROP))
def pred(K,l): return np.exp(np.interp(np.log(l),np.log([2.159,3.35,4.6]),[np.log(666.7e6)-.921*K,np.log(309.5e6)-.921*(K-.05),np.log(171.8e6)-.921*(K-.05)]))
sw={}
def lam(d,x,y):
    if d not in sw:
        w=fits.open(CAL+f'spectral_wcs_D{d}_spx_cal-swcs-v5-2026-191.fits'); a=[h.data for h in w if h.data is not None and getattr(h.data,'shape',())==(2040,2040)]; sw[d]=a[0]
    return sw[d][min(max(int(round(y)),0),2039),min(max(int(round(x)),0),2039)]
BADB=sum(1<<b for b in [0,1,2,6,7,9,10,11,14,15,17,19])
F=[pickle.load(open(f,'rb')) for f in sorted(glob.glob(T+'data/sx/*.pkl'))]
st=.5; gr=np.arange(-9,9.01,st); GX,GY=np.meshgrid(gr,gr); SIG=.55
def run(det,lo,hi):
    S={0:[np.zeros_like(GX),np.zeros_like(GX)],1:[np.zeros_like(GX),np.zeros_like(GX)]}; MO={0:np.zeros_like(GX),1:np.zeros_like(GX)}; pos={0:[],1:[]}; n=[0,0]; Ls=[]
    single={i:{0:np.zeros_like(GX),1:np.zeros_like(GX)} for i in g.index[(g.sb<75)&(g.sb>4)]}
    for r in F:
        if r['det']!=det: continue
        l=lam(det,r['x'],r['y'])
        if not lo<=l<hi: continue
        jan=int(60960<r['mjd']<61170); w=WCS(fits.Header.fromstring(r['hdr'])); xs,ys=w.all_world2pix(g.RA_ICRS.values,g.DE_ICRS.values,0,quiet=True); bx,by=[float(q) for q in w.all_world2pix(BR,BD,0,quiet=True)]
        im=r['im'].astype(float)*23.5044*37.8; X,Y=np.meshgrid(np.arange(29)+r['xi']-14-bx,np.arange(29)+r['yi']-14-by); ok=((r['fl']&BADB)==0)&np.isfinite(im)
        far=np.hypot(X,Y); u=ok&(far>9.5)
        if u.sum()<30: continue
        sky=np.median(im[u]); W=np.zeros_like(GX); V=np.zeros_like(GX); q=ok&(np.abs(X)<11)&(np.abs(Y)<11); D2=(GX[...,None]-X[q])**2+(GY[...,None]-Y[q])**2; k_=np.exp(-D2/2/.35**2); W=k_.sum(-1); V=(k_*(im[q]-sky)).sum(-1)
        S[jan][0]+=V; S[jan][1]+=W; n[jan]+=1; Ls.append(l)
        for i in single:
            dx,dy=xs[i]-bx,ys[i]-by
            if abs(dx)<12 and abs(dy)<12: m=np.exp(-((X[q]-dx)**2+(Y[q]-dy)**2)/2/SIG**2)/(2*np.pi*SIG**2); single[i][jan]+=(k_*m).sum(-1)
        pos[jan].append((xs[tg]-bx,ys[tg]-by))
    M={j:S[j][0]/S[j][1] for j in S}; D=M[0]-M[1]; T1={i:single[i][0]/S[0][1]-single[i][1]/S[1][1] for i in single}; L=np.median(Ls); R0=np.hypot(GX,GY); ring=(R0>2.2)&(R0<8.5)&np.isfinite(D)
    use=[i for i in single if i!=tg and i not in DROP and pred(g.K[i],L)>8 and g.sb[i]>9]
    MODEL=sum(pred(g.K[i],L)*T1[i] for i in use); 
    # smooth part of the difference: low-order polynomial x 1/r terms, plus scale; fit star flux with local 2 px window
    def flux(tmpl,base):
        w=ring&(np.abs(tmpl)>.02*np.abs(tmpl).max())|(ring&(np.hypot(GX-p0[0],GY-p0[1])<2.2))|(ring&(np.hypot(GX+p0[0],GY+p0[1])<2.2))
        sgn=np.where(GX*p0[0]+GY*p0[1]>0,1.,0.); C=np.array([tmpl[w],sgn[w],1-sgn[w],(GX*sgn)[w],(GY*sgn)[w],(GX*(1-sgn))[w],(GY*(1-sgn))[w]]).T; c=np.linalg.lstsq(C,base[w],rcond=None)[0]; return c[0]
    out=[]; v0=np.mean(pos[0],0); v1=np.mean(pos[1],0); p0=v0; ft=flux(T1[tg],D-MODEL); print(f'D{det} {lo}-{hi} um, frames Aug {n[0]} Jan {n[1]}, star at detector offset Aug {v0.round(2)} Jan {v1.round(2)}: star {ft:.0f} uJy (with the other stars left in {flux(T1[tg],D):.0f}); expected unfaded {pred(15.40,L):.0f}, faded to 5% {.05*pred(15.40,L):.0f}')
    ps=[]                                                            # known stars, freed one at a time
    for i in use:
        if 14<g.sb[i]<40 and pred(g.K[i],L)>60 and g.cl[i]:
            j=T1[i]; m=np.unravel_index(np.nanargmax(np.where(ring,j,-9)),j.shape); p0=(GX[m],GY[m]); ps.append((round(g.sb[i]),round(pred(g.K[i],L)),round(flux(j,D-MODEL+pred(g.K[i],L)*j))))
    print('   known stars (distance, expected, found):',ps)
    em=[]; ang=np.arctan2(v0[1],v0[0]); rr=np.hypot(*v0)
    for a in np.arange(20,341,20):
        if abs(a-180)<25: continue
        t=np.radians(a); c,s=np.cos(t),np.sin(t); q0=(c*v0[0]-s*v0[1],s*v0[0]+c*v0[1]); q1=(c*v1[0]-s*v1[1],s*v1[0]+c*v1[1]); G=lambda q: np.exp(-((GX-q[0])**2+(GY-q[1])**2)/2/(SIG**2+.35**2))/(2*np.pi*(SIG**2+.35**2)); p0=q0; em.append((a,flux(G(q0)-G(q1),D-MODEL)))
    e=np.array([x[1] for x in em]); print('   other angles on the ring:',[f'{a}:{x:.0f}' for a,x in em],'rms %.0f max %.0f'%(np.sqrt((e**2).mean()),e.max()))
    return ft
for d,lo,hi in ((5,3.82,4.42),(5,3.82,4.1),(5,4.1,4.42),(6,4.42,5.02),(6,4.42,4.7),(6,4.7,5.02)): run(d,lo,hi)
