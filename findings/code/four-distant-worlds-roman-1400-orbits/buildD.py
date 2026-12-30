"""Tables and image stacks for the entry on S140, S068, S117 and S067."""
import sys; from finB import *; from elem import el; import matplotlib; matplotlib.use('Agg'); from PIL import Image,ImageOps
K,A_=sys.argv[1:]; IDS=['R1400-S140','R1400-S068','R1400-S117','R1400-S067']; rows=[];orb_=[]
for i in IDS:
    o=objB(i)
    if i=='R1400-S067': p,P=pickle.load(open('final_all_S067.pkl','rb')); passed=True; fs=glob.glob(f'cut/{i}_*.npz')+glob.glob(f'old/{i}_*.npz')+glob.glob(f'old2/{i}_*.npz')
    else:
        p,P,passed=pickle.load(open(f'fin_{i}.pkl','rb')); fs=files(i)+glob.glob(f'hold/{i}_*.npz')+(glob.glob(f'oldC/{i}_*.npz') if passed else [])
        D=oldmaps(o,sorted(glob.glob(f'oldC/{i}_*.npz')),np.load(f'ls_{i}.npy')); pt=pickle.load(open(f'testC_{i}.pkl','rb'))[0]; v=vals(o,pt,D); T=np.array([m['mjd'] for m in D]); w=o.sky(pt,utc2tdb(T),obs_ctio(T))[0]; L={(round(float(r['mjd']),5),r['band']):r for r in csv.DictReader(open(f'oldC_{i}.csv'))}
        for m,x,q in zip(D,v,w):
            l=[r for (t,b),r in L.items() if b==m['band'] and abs(t-m['mjd'])<2e-5][0]
            if x!=0: rows.append([i,f"{m['mjd']:.6f}",m['night'],m['band'],f'{np.degrees(np.arctan2(q[1],q[0]))%360:.6f}',f'{np.degrees(np.arcsin(q[2])):.6f}',f'{x:.3f}',f"{m['s']:.4f}",l['md5'],l['hdu'],l['prop']])
    E=el(o,p); b=bary(o,p); er=np.array([bary(o,q) for q in P[::3]]).std(0); x,v=o.state(p); t=[float(os.path.basename(f).split('_')[1]) for f in fs]
    orb_.append([i.replace('R1400-','')]+[f'{E[k]:.6f}' for k in('a','e','i','node','peri','M0')]+[f"{E['n']:.8f}",f"{E['epoch']:.5f}"]+[f'{k:.5f}' for k in b]+[f'{k:.5f}' for k in er]+[f'{k:.12f}' for k in(*x,*v)]+[f"{E['years_from_perihelion']:.1f}",f'{min(t):.4f}',f'{(o.t.max()-min(t))/365.25:.2f}',len(fs)])
    N=26; g=np.arange(-N,N+1)*PX; U=[];W=[]
    for f in sorted(fs):
        z=np.load(f)
        if not z['fl'].size or str(z['band'])not in 'gri': continue
        t=np.array([float(z['mjd'])]); c=o.proj(o.sky(p,utc2tdb(t),obs_ctio(t))[0])[0]; X,Y=np.meshgrid(c[0]+g,c[1]+g); q=o.h+X[...,None]/206264.806*o.e+Y[...,None]/206264.806*o.n; ra=np.degrees(np.arctan2(q[...,1],q[...,0]))%360; de=np.degrees(np.arctan2(q[...,2],np.hypot(q[...,0],q[...,1]))); x,y=WCS(fits.Header.fromstring(str(z['hdr']))).world_to_pixel_values(ra,de); q=np.stack([np.ones_like(x),x/2000,y/2000],-1); x=x+q@z['cx']-z['x0']; y=y+q@z['cy']-z['y0']; r=z['raw'].astype('f4'); ny,nx=r.shape
        if x.min()<1 or y.min()<1 or x.max()>nx-2 or y.max()>ny-2: continue
        im=map_coordinates(r,[y,x],order=1)*10**(-.4*(float(z['zp'])-25)); im-=np.median(im); k=1.4826*np.median(abs(im))
        if k>0: U.append(np.clip(im,-4*k,4*k)); W.append(1/k**2)
    U=np.array(U);W=np.array(W)[:,None,None]; im=(U*W).sum(0)/W.sum(); sd=1.4826*np.median(abs(im-np.median(im))); a=np.clip((im/sd+3)/13,0,1)[::-1,::-1]; Image.fromarray((255*a**.9).astype('u1')).resize((512,512),Image.BICUBIC).convert('RGB').save(f"{A_}/{i[-4:].lower()}.webp",quality=82,method=6); print(i,'stacked',len(U),'fov arcsec',round((2*N+1)*PX,1),'years from perihelion',orb_[-1][-4],'arc yr',orb_[-1][-2],'images',len(fs),'peak S/N per pixel',round(im[N-2:N+3,N-2:N+3].max()/sd,1))
w=csv.writer(open(K+'/orbits.csv','w',newline=''),lineterminator='\n'); w.writerow('label,a_au,e,i_deg,node_deg,peri_deg,M0_deg,n_deg_per_day,epoch_jd_tdb,a_bary_au,e_bary,i_bary_deg,q_bary_au,r_bary_au,a_err,e_err,i_err,q_err,r_err,x_au,y_au,z_au,vx_au_d,vy_au_d,vz_au_d,years_since_perihelion,first_image_mjd,arc_years,images'.split(',')); w.writerows(orb_)
w=csv.writer(open(K+'/older_images.csv','w',newline=''),lineterminator='\n'); w.writerow('object,mjd_utc_mid,night,filter,ra_deg,dec_deg,snr_at_position,weight,archive_md5,archive_hdu_idx,proposal'.split(',')); w.writerows(sorted(rows))
