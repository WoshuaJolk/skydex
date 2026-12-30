"""Tables and figure for the S009 and S067 follow-up."""
import sys; from finB import *; import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
K,A_=sys.argv[1:]; o=objB(i); p,P=pickle.load(open('final_S067.pkl','rb')); pz,_=pickle.load(open(f'orbitB_{i}_0.pkl','rb')); S=np.load('des_src.npy')
A=prep(i)[2]; D=oldmaps(o,sorted(glob.glob(f'old/{i}_*.npz')),S); E=oldmaps(o,sorted(glob.glob(f'old2/{i}_*.npz')),np.load('des_src2.npy'))
L={}
for f in('chipsB.csv',f'oldB_{i}.csv',f'old2_{i}.csv'):
    for r in csv.DictReader(open(f)):
        if r['obj']==i: L[round(float(r['mjd']),5),r['band']]=r
rows=[]
for nm,M in(('search_2024',A),('test_2015_2018',D),('test_2013_2014',E)):
    v=vals(o,p,M); T=np.array([m['mjd'] for m in M]); w=o.sky(p,utc2tdb(T),obs_ctio(T))[0]; ra=np.degrees(np.arctan2(w[:,1],w[:,0]))%360; de=np.degrees(np.arcsin(w[:,2]))
    for m,x,a,d in zip(M,v,ra,de):
        if x==0: continue
        l=[q for (t,b),q in L.items() if b==m['band'] and abs(t-m['mjd'])<2e-5][0]; rows.append([i,nm,f"{m['mjd']:.6f}",m['night'],m['band'],f'{a:.6f}',f'{d:.6f}',f'{x:.3f}',f"{m['s']:.4f}",l['md5'],l['hdu'],l['prop']])
    print(nm,'used',sum(v!=0),'nights',len({m['night'] for m,x in zip(M,v) if x!=0}),'score %.2f'%sc(v,M))
rows.sort(key=lambda r:float(r[2]))
with open(K+'/images.csv','w',newline='') as f: w=csv.writer(f,lineterminator='\n'); w.writerow('object,set,mjd_utc_mid,night,filter,ra_predicted_deg,dec_predicted_deg,snr_at_predicted_position,weight,archive_md5,archive_hdu_idx,proposal'.split(',')); w.writerows(rows)
C,Z,V,_=pickle.load(open('t2013.pkl','rb'))
with open(K+'/shifted_2013_2014.csv','w') as f: f.write('dx_arcsec,dy_arcsec,score\n'); [f.write(f'{x:.1f},{y:.1f},{z:.3f}\n') for (x,y),z in zip(C,Z)]
pa,Pa,ba=fit(o,A+D+E,p); pickle.dump((pa,Pa),open('final_all_S067.pkl','wb')); b=bary(o,pa); er=np.array([bary(o,q) for q in Pa[::3]]).std(0); x,v=o.state(pa); print('ALL fit score %.2f Roman chi2 %.1f'%(ba[1],ba[2]),b.round(4),er.round(4),'sets',[round(sc(vals(o,pa,M),M),2) for M in(A,D,E)],'earlier fit',bary(o,p).round(4)); vv=vals(o,pa,A+D+E); n_={}
for m,xx in zip(A+D+E,vv): n_.setdefault(m['night'],[]).append(xx*m['s'])
print('nights',len(n_),'positive',sum(sum(q)>0 for q in n_.values())); H=o.elems(pa); print('heliocentric',np.round(H,4))
p_table=p; p=pa
with open(K+'/orbit.csv','w') as f: f.write('object,epoch_mjd_tdb,x_au,y_au,z_au,vx_au_d,vy_au_d,vz_au_d,a_bary_au,e_bary,i_deg,q_bary_au,r_bary_au,a_err,e_err,i_err,q_err,r_err\n'+','.join([i,str(T0),*[f'{k:.12f}' for k in(*x,*v)],*[f'{k:.5f}' for k in b],*[f'{k:.5f}' for k in er]])+'\n')
G=np.array([25,27.5]);
import re
for bd in 'griz':  # rough magnitudes from the mean flux, zero points tied to Gaia G then moved to the filter as in final.py
    M=[m for m in A+D+E if m['band']==bd]; v=vals(o,p,M); s=np.array([m['s']/RATIO[bd] for m in M]); k=v!=0; f=(v[k]*s[k]).sum()/(s[k]**2).sum(); e=(s[k]**2).sum()**-.5; print(bd,'mag on Gaia-G zero point %.2f +- %.2f n %d'%(25-2.5*np.log10(f),1.086*e/f,k.sum()))
N=22; g=np.arange(-N,N+1)*PX
def stack(fs,dx=0,dy=0):
    U=[];W=[]
    for f in fs:
        z=np.load(f)
        if not z['fl'].size: continue
        t=np.array([float(z['mjd'])]); c=o.proj(o.sky(p,utc2tdb(t),obs_ctio(t))[0])[0]+[dx,dy]; X,Y=np.meshgrid(c[0]+g,c[1]+g); q=o.h+X[...,None]/206264.806*o.e+Y[...,None]/206264.806*o.n; ra=np.degrees(np.arctan2(q[...,1],q[...,0]))%360; de=np.degrees(np.arctan2(q[...,2],np.hypot(q[...,0],q[...,1]))); x,y=WCS(fits.Header.fromstring(str(z['hdr']))).world_to_pixel_values(ra,de); q=np.stack([np.ones_like(x),x/2000,y/2000],-1); x=x+q@z['cx']-z['x0']; y=y+q@z['cy']-z['y0']; r=z['raw'].astype('f4'); ny,nx=r.shape
        if x.min()<1 or y.min()<1 or x.max()>nx-2 or y.max()>ny-2: continue
        im=map_coordinates(r,[y,x],order=1)*10**(-.4*(float(z['zp'])-25)); im-=np.median(im); k=1.4826*np.median(abs(im)); 
        if k<=0: continue
        U.append(np.clip(im,-5*k,5*k)); W.append(1/k**2)
    U=np.array(U);W=np.array(W)[:,None,None]; return (U*W).sum(0)/W.sum(),len(U)
F=[sorted(glob.glob(f'cut/{i}_*.npz')),sorted(glob.glob(f'old/{i}_*.npz')+glob.glob(f'old2/{i}_*.npz'))]
fig,ax=plt.subplots(1,4,figsize=(8.4,2.6))
for k,(fs,d) in enumerate([(F[0],0),(F[0],14),(F[1],0),(F[1],14)]):
    im,n=stack(fs,d,d); a=ax[k]; sd=1.4826*np.median(abs(im-np.median(im))); a.imshow((im/sd)[:,::-1],origin='lower',extent=[g[0],g[-1]]*2,cmap='gray',vmin=-3,vmax=7); a.set_xticks([]);a.set_yticks([])
    for s in((-2.8,-1.5),(1.5,2.8)): a.plot(s,(0,0),c='#ffb000',lw=1.6)
    a.set_xlim(g[0],g[-1]); a.text(.04,.04,f'{n} images',transform=a.transAxes,color='w',fontsize=8); a.set_title(['2024, on the path','2024, 20″ away','2013–18, on the path','2013–18, 20″ away'][k],fontsize=9)
fig.tight_layout(pad=.4); fig.savefig('s067.png',dpi=130); from PIL import Image; Image.open('s067.png').convert('RGB').save(A_+'/s067.webp',quality=84)
