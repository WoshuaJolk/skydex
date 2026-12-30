"""walled.py: is a whole neighborhood of a galaxy walled in? Squares of one side on Webb's maps (maps/GALAXY.npz from grid.py).
A: how much starlight could be caught at most, if ALL light at 21 micrometers were waste heat.
B: light at 21 micrometers beyond what the soot bands explain, as a share of the starlight, and four vetoes for natural causes.
   python walled.py practice GALAXY   planted neighborhoods of all sizes, shares and temperatures (practice galaxies, and others only after their opening)
   python walled.py test GALAXY       planted neighborhoods of 200 pc radius with half of the starlight caught; nothing else is shown
   python walled.py open GALAXY       the real maps, once, only after the test"""
import sys,json,numpy as np
from scipy.ndimage import median_filter,gaussian_filter
h,k,c=6.626e-34,1.381e-23,2.998e8; LSUN=3.828e26/(3.0857e16)**2
BOX={'F770W':(6.6,8.8),'F1000W':(9.0,11.0),'F1130W':(10.95,11.65),'F2100W':(18.5,23.2)}; ALL=list(BOX)+['F360M']
STAR=200.        # suns per square parsec for 1 MJy/sr at 3.6 micrometers, low end (old stars): makes every share larger
ZERO=.1          # MJy/sr, how far the zero of the 21-micrometer pictures can be off
SZERO=.02        # the same at 3.6 micrometers
SHARE=.2         # mark of part B
FLOOR=.08        # MJy/sr at 3.6 micrometers: a square counts only if the squares around it carry at least this much starlight
def B(nu,T): return 2*h*nu**3/c**2/np.expm1(h*nu/k/T)
def heat(T,_m={}):
    if T not in _m:
        nu=np.logspace(11,15,20000); tot=np.trapezoid(B(nu,T),nu); _m[T]={b:float(B(nu,T)[(nu>c/z*1e6)&(nu<c/a*1e6)].mean()/tot*LSUN/(4*np.pi)*1e20) for b,(a,z) in BOX.items()}
    return _m[T]
def nebulae(g,M):
    """share of light from gas lit by young stars: map of cataloged nebulae (Groves 2023; area in pixels of 0.2 arcsec, drawn as circles)"""
    name={'ngc628':'NGC0628'}.get(g,g.upper()); st=float(M['step']); ny,nx=M['F2100W'].shape; N=np.zeros((ny,nx),'f4'); ra,de=M['ra'],M['dec']; H=np.zeros((ny,nx))
    j0,i0=ny//2,nx//2; J=np.array([[ra[j0,i0+1]-ra[j0,i0],ra[j0+1,i0]-ra[j0,i0]],[de[j0,i0+1]-de[j0,i0],de[j0+1,i0]-de[j0,i0]]]); V=np.linalg.inv(J); yy,xx=np.mgrid[:ny,:nx]; n=0
    for l in open('neb/groves.tsv'):
        p=l.split('\t')
        if p[0].strip()!=name: continue
        dx,dy=V@[float(p[2])-ra[j0,i0],float(p[3])-de[j0,i0]]; x,y=i0+dx,j0+dy; r=np.sqrt(float(p[5])*.04/np.pi)/st+.5*.9/st
        if not(-r<x<nx+r and -r<y<ny+r): continue
        n+=1; a,b=max(0,int(y-r)),max(0,int(x-r)); s=np.s_[a:int(y+r)+2,b:int(x+r)+2]; d=((yy[s]-y)**2+(xx[s]-x)**2<=r*r); N[s]=np.maximum(N[s],d)
        if d.any(): H[s]+=d/d.sum()*(float(p[7]) if p[7].strip() else float(p[6]))
    f=1/2.3548/st; return N,.9*gaussian_filter(H,.9*f)+.1*gaussian_filter(H,5.*f),n          # sharpness of the maps, a tenth of the light in wings 5 arcsec wide
def middle(a,ax):
    """median along one axis, holes left out (sorts holes to the end; much faster than numpy's nanmedian)"""
    s=np.sort(a,axis=ax); m=np.isfinite(a).sum(ax,keepdims=True); lo=np.maximum((m-1)//2,0); hi=np.maximum(m//2,0); hi=np.minimum(hi,a.shape[ax]-1); v=(np.take_along_axis(s,lo,ax)+np.take_along_axis(s,hi,ax))/2; return np.where(m>0,v,np.nan).squeeze(ax)
def squares(M,n,dy=0,dx=0,full=.8):
    ny,nx=M['F2100W'].shape; my,mx=(ny-dy)//n,(nx-dx)//n
    def cut(a): return a[dy:dy+my*n,dx:dx+mx*n].reshape(my,n,mx,n).swapaxes(1,2).reshape(my,mx,n*n)
    ok=cut(np.all([np.isfinite(M[b]) for b in ALL],0)); C={b:np.where(ok,cut(M[b]),np.nan) for b in ALL}; use=ok.mean(2)>=full
    o={b:np.where(use,middle(C[b],2),np.nan) for b in ALL}; o['mean21']=np.where(use,np.nanmean(C['F2100W'],2),np.nan); o['use']=use
    if 'neb' in M: o['neb']=np.where(use,cut(M['neb']).mean(2),np.nan)
    return o
def ring(a,d=1):
    """middle value of the squares d steps around each square (8 for d=1, 16 for d=2)"""
    p=np.pad(a,d,constant_values=np.nan); ny,nx=a.shape; s=np.stack([p[d+j:d+j+ny,d+i:d+i+nx] for j in range(-d,d+1) for i in range(-d,d+1) if max(abs(j),abs(i))==d]); return np.where(np.isfinite(s).sum(0)>=4*d,middle(s,0),np.nan)
def soot(o,use=None):
    """usual line 21 = a x 7.7 + z of this galaxy, robust"""
    u=o['use'] if use is None else use; x,y=o['F770W'][u],o['F2100W'][u]; w=np.ones(len(x))
    for _ in range(40):
        q=np.sqrt(w/np.maximum(x,.3)); p=np.linalg.lstsq(np.c_[x,np.ones(len(x))]*q[:,None],y*q,rcond=None)[0]; r=(y-p[0]*x-p[1])/np.sqrt(np.maximum(x,.3)); s=1.4826*np.median(abs(r)); w=1/(1+(r/(2*s))**2)
    return p
def share(o,p,T=150):
    e=(o['F2100W']-p[0]*o['F770W']-p[1])/heat(T)['F2100W']; S=np.maximum(o['F360M']-SZERO,.002)*STAR; q=e/S; return q/(1+abs(q))
def atmost(o,T,which='mean21'):
    S=np.maximum(o['F360M']-SZERO,.002)*STAR; q=(o[which]+ZERO)/heat(T)['F2100W']/S; return q/(1+q)
def center(g,M,n,dy=0,dx=0):
    """squares within 1 kpc of the brightest starlight"""
    S=np.nan_to_num(median_filter(np.nan_to_num(M['F360M'][::3,::3]),5)); j,i=np.unravel_index(S.argmax(),S.shape); return j*3,i*3
def plant(M,y,x,r,cc,T):
    """neighborhood of radius r (pixels): share cc of the starlight caught and given off as heat of T; the dust stays as it is"""
    yy,xx=np.mgrid[:M['F2100W'].shape[0],:M['F2100W'].shape[1]]; f=1/(1+np.exp((np.hypot(yy-y,xx-x)-r)/.8)); L=np.maximum(M['F360M']-SZERO,0)*STAR*cc*f; m=dict(M); m['F360M']=(M['F360M']-SZERO)*(1-cc*f)+SZERO
    for b in BOX: m[b]=M[b]+heat(T)[b]*L
    return m
HA=100.          # 21-micrometer light (nu L_nu) that gas lit by young stars gives at most, in units of its H-alpha light (Calzetti 2007: 32 if all young stars hide in dust)
def around(o):
    return np.fmax(ring(o['F360M']),ring(o['F360M'],2))
def judge(o,p,Hsq,n,st,far):
    """share beyond soot and the reasons against as a sum: 1 center, 2 gas lit by young stars, 4 starlight not missing. Hsq: H-alpha flux per square, 1e-23 W/m2"""
    q=share(o,p); e=(o['F2100W']-p[0]*o['F770W']-p[1])*1e6*1e-26*(c/21e-6)*(n*st/206265)**2      # W/m2 in the square
    S=np.maximum(o['F360M']-SZERO,.002); R=np.fmin(S/(ring(o['F360M'])-SZERO),S/(ring(o['F360M'],2)-SZERO))
    return q,(far<1.)*1+(e<=HA*Hsq*1e-23)*2+(R>=1.1-q/2)*4,R,e/(Hsq*1e-23+1e-30)
def light(H,n,dy,dx):
    my,mx=(H.shape[0]-dy)//n,(H.shape[1]-dx)//n; return H[dy:dy+my*n,dx:dx+mx*n].reshape(my,n,mx,n).sum((1,3))
def look(M,H,D,p,sides=(200,400),cy=None,cx=None,box=None):
    """all squares above the mark at four half shifts; box: only this window (y0,y1,x0,x1)"""
    st=float(M['step']); out=[]; y0,x0=0,0; m=M; h_=H
    if box: y0,y1,x0,x1=box; m={b:(v[y0:y1,x0:x1] if getattr(v,'ndim',0)==2 else v) for b,v in M.items()}; h_=H[y0:y1,x0:x1]
    for side in sides:
        n=max(3,int(round(side/(D*1e6/206265)/st)))
        for dy in(0,n//2):
            for dx in(0,n//2):
                o=squares(m,n,dy,dx); J,I=np.indices(o['use'].shape); Y,X=y0+dy+(J+.5)*n,x0+dx+(I+.5)*n; far=np.hypot(Y-cy,X-cx)*st*D*1e3/206265
                q,v,R,r=judge(o,p[side],light(h_,n,dy,dx),n,st,far)
                for j,i in zip(*np.where(o['use']&(around(o)>=FLOOR)&(q>SHARE))): out.append((side,Y[j,i],X[j,i],q[j,i],int(v[j,i]),R[j,i],r[j,i],o['F2100W'][j,i],o['F770W'][j,i],o['F1000W'][j,i],o['F1130W'][j,i],o['F360M'][j,i],far[j,i]))
    return out
def load(g):
    M=dict(np.load(f'maps/{g}.npz')); D=json.load(open('dist.json'))[{'ngc628':'ngc0628'}.get(g,g)]; M['neb'],H,_=nebulae(g,M); cy,cx=center(g,M,0); st=float(M['step']); p={}
    for s in(200,400): o=squares(M,max(3,int(round(s/(D*1e6/206265)/st)))); p[s]=soot(o,o['use']&(around(o)>=FLOOR))
    return M,H,D,cy,cx,p
def practice(g,N=40,seed=11,shares=(.1,.2,.3,.5,.9),show=True):
    M,H,D,cy,cx,p=load(g); st=float(M['step']); pc=D*1e6/206265*st; rng=np.random.default_rng(seed); n=int(round(400/pc)); o=squares(M,n); A=np.kron(np.nan_to_num(around(o))>=FLOOR,np.ones((n,n),bool)); ok=np.all([np.isfinite(M[b]) for b in ALL],0); yy,xx=np.indices(ok.shape); u=ok.copy(); u[A.shape[0]:]=u[:,A.shape[1]:]=False; u[:A.shape[0],:A.shape[1]]&=A; u&=np.hypot(yy-cy,xx-cx)*pc>1000+400; ys,xs=np.where(u); print(g,'D %.2f Mpc'%D,'pixel %.1f pc'%pc,'line',{s:v.round(3).tolist() for s,v in p.items()}); T={}
    for r in(100,200,400):
        for t in(100,150,200,300):
            row=[]
            for cc in shares:
                hit=[0,0]
                for q in rng.choice(len(ys),N,replace=False):
                    y,x=ys[q],xs[q]; w=int((r+1100)/pc)+2; b=(max(0,y-w),min(ok.shape[0],y+w),max(0,x-w),min(ok.shape[1],x+w)); s=np.s_[b[0]:b[1],b[2]:b[3]]
                    m={k_:(v[s] if getattr(v,'ndim',0)==2 else v) for k_,v in M.items()}; m=plant(m,y-b[0],x-b[2],r/pc,cc,t); f=look(m,H[s],D,p,cy=cy-b[0],cx=cx-b[2])
                    near=[z for z in f if np.hypot(z[1]-(y-b[0]),z[2]-(x-b[2]))*pc<=max(r,150)]; hit[0]+=bool(near); hit[1]+=any(z[4]==0 for z in near)
                row.append('%3d/%3d'%(100*hit[0]//N,100*hit[1]//N)); T[r,t,cc]=hit[1]/N
            print(' radius %d pc, %d K: '%(r,t),'  '.join(row),flush=True)
    return T
def test(g,N=60,seed=23):
    M,H,D,cy,cx,p=load(g); st=float(M['step']); pc=D*1e6/206265*st; rng=np.random.default_rng(seed); n=int(round(400/pc)); o=squares(M,n); a=around(o); A=np.kron(np.nan_to_num(a)>=FLOOR,np.ones((n,n),bool)); L=np.kron(np.nan_to_num(a),np.ones((n,n))); ok=np.all([np.isfinite(M[b]) for b in ALL],0); yy,xx=np.indices(ok.shape); u=ok.copy(); u[A.shape[0]:]=u[:,A.shape[1]:]=False; u[:A.shape[0],:A.shape[1]]&=A; u&=np.hypot(yy-cy,xx-cx)*pc>1400; ys,xs=np.where(u); R=dict(galaxy=g,distance=D,pixel_pc=pc,found={},found_by_starlight={})
    q=min((float(l.split('\t')[10]),float(l.split('\t')[2]),float(l.split('\t')[3])) for l in open('neb/groves.tsv') if l.startswith({'ngc628':'NGC0628'}.get(g,g.upper())) and l.split('\t')[10].strip()); R['center_check_kpc']=float(np.hypot((q[1]-M['ra'][cy,cx])*np.cos(np.radians(q[2])),q[2]-M['dec'][cy,cx])*3600*D*1e3/206265); R['center_check_r25']=q[0]
    for t in(100,150,200,300):
        hit=[]; w8=[]
        for q in rng.choice(len(ys),N,replace=False):
            y,x=ys[q],xs[q]; w=int(1300/pc)+2; b=(max(0,y-w),min(ok.shape[0],y+w),max(0,x-w),min(ok.shape[1],x+w)); s=np.s_[b[0]:b[1],b[2]:b[3]]
            m={k_:(v[s] if getattr(v,'ndim',0)==2 else v) for k_,v in M.items()}; m=plant(m,y-b[0],x-b[2],200/pc,.5,t); hit.append(any(z[4]==0 and np.hypot(z[1]-(y-b[0]),z[2]-(x-b[2]))*pc<=200 for z in look(m,H[s],D,p,cy=cy-b[0],cx=cx-b[2]))); w8.append(L[y,x])
        R['found'][t]=float(np.mean(hit)); R['found_by_starlight'][t]=float(np.average(hit,weights=w8))
    R['share']=min(min(R[k_][t] for t in(100,150,200)) for k_ in('found','found_by_starlight')); R['passed']=R['found'][150]>=.7
    print('%s %.2f Mpc | half caught, 200 pc radius, 100/150/200/300 K: %s, by starlight %s | %s | center: nebula at %.3f R25 lies %.2f kpc away'%(g,D,' '.join('%.0f'%(100*v) for v in R['found'].values()),' '.join('%.0f'%(100*v) for v in R['found_by_starlight'].values()),'PASSED' if R['passed'] else "MISSED: part B can't tell",R['center_check_r25'],R['center_check_kpc']),flush=True); return R
def opened(g):
    M,H,D,cy,cx,p=load(g); st=float(M['step']); pc=D*1e6/206265*st; r=dict(galaxy=g,distance=D,line={str(k_):v.round(4).tolist() for k_,v in p.items()},center=[float(M['ra'][cy,cx]),float(M['dec'][cy,cx])])
    for side in(200,400):
        n=max(3,int(round(side/pc))); o=squares(M,n); u=o['use']&(around(o)>=FLOOR); J,I=np.indices(u.shape); far=np.hypot((J+.5)*n-cy,(I+.5)*n-cx)*pc/1e3; q,v,R,x=judge(o,p[side],light(H,n,0,0),n,st,far)
        S=np.maximum(o['F360M']-SZERO,0)*350*(n*pc)**2; O=u&(far>=1.); r[str(side)]=dict(squares=int(u.sum()),outside_center=int(O.sum()),cut_by_floor=int((o['use']&~u).sum()),suns_outside_center=float(S[O].sum()),blinded_by_hydrogen=int((O&(HA*light(H,n,0,0)*1e-23>=.25*heat(150)['F2100W']*np.maximum(o['F360M']-SZERO,0)*STAR*1e-20*(c/21e-6)*(n*st/206265)**2)).sum()),kpc2=float(u.sum()*(n*pc)**2/1e6),suns=float(S[u].sum()),beyond_soot=np.percentile(q[u],[0,1,5,50,95,99,100]).round(3).tolist(),above=int((O&(q>SHARE)).sum()),below=int((O&(q<-SHARE)).sum()),at_most={T:{w:[float((atmost(o,T,w)[u]<c_).mean().round(4)) for c_ in(.1,.25,.5)]+np.percentile(atmost(o,T,w)[u],[50,95,100]).round(3).tolist() for w in('mean21','F2100W')} for T in(100,150,200,300)})
        r[str(side)]['at_most_list']=[[round(float(a),3) for a in atmost(o,150)[u]],[round(float(a),3) for a in atmost(o,100)[u]]]
    L=look(M,H,D,p,cy=cy,cx=cx); neb=np.argwhere(M['neb']>0); P=[]
    for z in sorted(L,key=lambda z:(z[4]>0,-z[3])):          # one entry per place: squares closer than 500 pc belong together, one without a veto leads
        for w in P:
            if np.hypot(w['y']-z[1],w['x']-z[2])*pc<500: w['squares']+=1; break
        else: P.append(dict(side=z[0],y=z[1],x=z[2],ra=float(M['ra'][int(z[1]),int(z[2])]),dec=float(M['dec'][int(z[1]),int(z[2])]),share=round(float(z[3]),3),veto=z[4],starlight=round(float(z[5]),2),heat_over_halpha=round(float(min(z[6],1e6)),1),m21=float(z[7]),m77=float(z[8]),m10=float(z[9]),m113=float(z[10]),m36=float(z[11]),kpc=round(float(z[12]),2),nebula_pc=float(np.hypot(*(neb-[z[1],z[2]]).T).min()*pc) if len(neb) else None,squares=1))
    r['places']=P; r['left']=sum(w['veto']==0 for w in P); print(g,'squares of 400 pc',r['400']['squares'],'at most (all light is heat, 100 K/150 K) 95 in 100 below',r['400']['at_most'][100]['mean21'][4],r['400']['at_most'][150]['mean21'][4],'places above the mark',len(P),'left',r['left'],flush=True); return r
if __name__=='__main__':
    if sys.argv[1]=='open':
        import os; G=[]
        for g in sys.argv[2:]:
            f=f'out/{g}.json'
            if os.path.exists(f): sys.exit(f+' exists: a galaxy is opened once')
            if not os.path.exists(f'out/test-{g}.json'): sys.exit('no test yet')
            json.dump(opened(g),open(f,'w'),indent=1)
    if sys.argv[1]=='test':
        for g in sys.argv[2:]: json.dump(test(g),open(f'out/test-{g}.json','w'),indent=1)
    if sys.argv[1]=='practice':
        print('found in 100 / found and not thrown out, for shares 10, 20, 30, 50, 90 percent')
        for g in sys.argv[2:]: practice(g)
