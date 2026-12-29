"""Tables and image stacks for the five objects added on 2026-12-29: R1400-S084, D021, D030, D031 and D042."""
import sys; from runE import *; from finB import bary,vals,sc; from elem import el; from PIL import Image
K,A_=sys.argv[1:3]; IDS=sys.argv[3].split(','); HOLD='decam_hold'; MERGE=len(sys.argv)>4; orb_=[];im_=[];sh=[];old_=[];shO=[]; hdr=open(K+'/orbits.csv').readline().strip().split(',')
import functools
@functools.lru_cache(4)
def ZL(f): z=np.load(f); return {k:z[k] for k in('hdr','x0','y0','cx','cy','raw','zp')}
def cat(f): return {(round(float(r['mjd']),5),r['band'],int(r['hdu'])):r for r in csv.DictReader(open(f))}
for i in ([] if MERGE else IDS):
    o=objB(i); p,P,z,C,A,H=pickle.load(open(f'finE_{i}.pkl','rb')); pf=pickle.load(open(f'frozE_{i}.pkl','rb'))[0]; L=cat('chipsS.csv' if 'S084' in i else 'chipsD2.csv'); L={k:r for k,r in L.items() if r['obj']==i}; use=[]
    for M,q,u in((A,p,'search'),(H,pf,'set aside')):
        v=vals(o,q,M); T=np.array([m['mjd'] for m in M]); w=o.sky(q,utc2tdb(T),obs_ctio(T))[0]; ra=np.degrees(np.arctan2(w[:,1],w[:,0]))%360; de=np.degrees(np.arcsin(w[:,2]))
        for m,x,a,d in zip(M,v,ra,de):
            if x==0: continue
            l=[r for (t,b,h),r in L.items() if b==m['band'] and abs(t-m['mjd'])<2e-5 and float(r['ra_lo'])-.02<a<float(r['ra_hi'])+.02 and float(r['de_lo'])-.02<d<float(r['de_hi'])+.02]
            best=None
            for r in l:   # the detector whose map holds this position
                f=f"{CUT if u=='search' else HOLD}/{i}_{float(r['mjd']):.5f}_{r['band']}_{r['hdu']}.npz"
                if os.path.exists(f):
                    zz=ZL(f); x_,y_=WCS(fits.Header.fromstring(str(zz['hdr']))).world_to_pixel_values(a,d); ny,nx=zz['raw'].shape
                    if 0<=x_-zz['x0']<nx and 0<=y_-zz['y0']<ny: best=(r,f)
            if best is None: print('no detector for',i,m['mjd'],m['band']); continue
            im_.append([i,f"{m['mjd']:.6f}",m['night'],m['band'],f'{a:.6f}',f'{d:.6f}',f'{x:.3f}',f"{m['s']:.4f}",u,best[0]['md5'],best[0]['hdu'],best[0]['prop']]); use.append((m['mjd'],best[1],m['night']))
    OL=[]
    if os.path.exists(f'finO_{i}.pkl'):
        p,P,D=pickle.load(open(f'finO_{i}.pkl','rb')); pt,zt,Nt=pickle.load(open(f'testC_{i}.pkl','rb')); v=vals(o,pt,D); T=np.array([m['mjd'] for m in D]); w=o.sky(pt,utc2tdb(T),obs_ctio(T))[0]; LO=list(csv.DictReader(open(f'oldC_{i}.csv')))
        for m,x,q in zip(D,v,w):
            if x==0: continue
            r=[r for r in LO if r['band']==m['band'] and abs(float(r['mjd'])-m['mjd'])<2e-5 and os.path.exists(f"decam_oldC/{i}_{float(r['mjd']):.5f}_{r['band']}_{r['hdu']}.npz")][0]
            OL.append([i,f"{m['mjd']:.6f}",m['night'],m['band'],f'{np.degrees(np.arctan2(q[1],q[0]))%360:.6f}',f'{np.degrees(np.arcsin(q[2])):.6f}',f'{x:.3f}',f"{m['s']:.4f}",r['md5'],r['hdu'],r['prop']]); use.append((m['mjd'],f"decam_oldC/{i}_{float(r['mjd']):.5f}_{r['band']}_{r['hdu']}.npz",m['night']))
        old_+=OL; shO+=[[i[-4:],f'{x:.3f}'] for x in Nt]; print(i,'older images on the path',len(OL),'test score %.2f'%zt)
    sh+=[[i[-4:],f'{x:.3f}'] for x in C]; E=el(o,p); b=bary(o,p); er=np.array([bary(o,q) for q in P[::3]]).std(0); x,v=o.state(p); t0=min(u[0] for u in use); R=[r for r in csv.DictReader(open('../lra/posall.csv')) if r['id']==i]; last=max(float(r['mjd_utc_mid']) for r in R)
    orb_.append([i[-4:]]+[f'{E[k]:.6f}' for k in('a','e','i','node','peri','M0')]+[f"{E['n']:.8f}",f"{E['epoch']:.5f}"]+[f'{k:.5f}' for k in b]+[f'{k:.5f}' for k in er]+[f'{k:.12f}' for k in(*x,*v)]+[f"{E['years_from_perihelion']:.1f}",f'{t0:.4f}',f'{(last-t0)/365.25:.2f}',len(use),len({u[2] for u in use}),f'{last:.4f}'])
    N=26; g=np.arange(-N,N+1)*PX; U=[];W=[]
    nz=0
    for m,f,n in use:
        if '_z_' in os.path.basename(f) or '_VR_' in os.path.basename(f): continue
        nz+=1; z=ZL(f); t=np.array([m]); c=o.proj(o.sky(p,utc2tdb(t),obs_ctio(t))[0])[0]; X,Y=np.meshgrid(c[0]+g,c[1]+g); q=o.h+X[...,None]/206264.806*o.e+Y[...,None]/206264.806*o.n; ra=np.degrees(np.arctan2(q[...,1],q[...,0]))%360; de=np.degrees(np.arctan2(q[...,2],np.hypot(q[...,0],q[...,1]))); x,y=WCS(fits.Header.fromstring(str(z['hdr']))).world_to_pixel_values(ra,de); q=np.stack([np.ones_like(x),x/2000,y/2000],-1); x=x+q@z['cx']-z['x0']; y=y+q@z['cy']-z['y0']; r=z['raw'].astype('f4'); ny,nx=r.shape
        if x.min()<1 or y.min()<1 or x.max()>nx-2 or y.max()>ny-2: continue
        im=map_coordinates(r,[y,x],order=1)*10**(-.4*(float(z['zp'])-25)); im-=np.median(im); k=1.4826*np.median(abs(im))
        if k>0: U.append(np.clip(im,-4*k,4*k)); W.append(1/k**2)
    U=np.array(U);W=np.array(W)[:,None,None]; im=(U*W).sum(0)/W.sum(); sd=1.4826*np.median(abs(im-np.median(im))); a=np.clip((im/sd+3)/13,0,1)[::-1,::-1]; Image.fromarray((255*a**.9).astype('u1')).resize((512,512),Image.BICUBIC).convert('RGB').save(f"{A_}/{i[-4:].lower()}.webp",quality=82,method=6); open(f'stackn_{i}.txt','w').write(f'{len(U)}'); print(i[-4:],'stacked',len(U),'images',len(use),'years',min(u[2] for u in use),max(u[2] for u in use),'arc',orb_[-1][-4],'peak S/N per pixel',round(im[N-2:N+3,N-2:N+3].max()/sd,1),'bary',b.round(3),'since perihelion',orb_[-1][-6],'props',sorted({r[-1] for r in im_ if r[0]==i}),flush=True)
if not MERGE: pickle.dump((orb_,im_,sh,old_,shO),open(f'partF_{IDS[0]}.pkl','wb')); sys.exit()
for i in IDS: a,b,c,d,e=(pickle.load(open(f'partF_{i}.pkl','rb'))+([],[]))[:5]; orb_+=a; im_+=b; sh+=c; old_+=d; shO+=e; open(f'stackn_{i}.txt','a').close()
old=[r for r in csv.reader(open(K+'/orbits.csv'))][1:]; old=[r for r in old if r[0] not in {i[-4:] for i in IDS}]; w=csv.writer(open(K+'/orbits.csv','w',newline=''),lineterminator='\n'); w.writerow(hdr); w.writerows(old+orb_)
def add(f,h,R,k):
    f=f'{K}/{f}'; O=[r for r in csv.reader(open(f))][1:] if os.path.exists(f) else []; s={r[0] for r in R}; w=csv.writer(open(f,'w',newline=''),lineterminator='\n'); w.writerow(h.split(',')); w.writerows(sorted([r for r in O if r[0] not in s]+R,key=k))
add('new_images.csv','object,mjd_utc_mid,night,filter,ra_deg,dec_deg,snr_at_position,weight,use,archive_md5,archive_hdu_idx,proposal',im_,lambda r:(r[0],float(r[1]),r[3])); add('new_shifted_scores.csv','object,score_on_shifted_sky',sh,lambda r:r[0])
add('older_images.csv','object,mjd_utc_mid,night,filter,ra_deg,dec_deg,snr_at_position,weight,archive_md5,archive_hdu_idx,proposal',old_,lambda r:(r[0],float(r[1]),r[3]))
add('shifted_scores.csv','object,best_score_on_shifted_sky',shO,lambda r:0)
