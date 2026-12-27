"""Reduce every raw epoch spectrum to band fluxes. usage: extract.py  -> data/bands/b_<bin>_<part>.parquet (resumable)
Flux in band = integral of the linearly interpolated spectrum between two pseudo-wavelengths (from ESA's DR4 dispersion table)."""
import pyarrow.parquet as pq,pyarrow as pa,numpy as np,os,glob,sys,gc
T=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))+'/data/'; O=T+'bands/'; O2=T+'grid/'; os.makedirs(O2,exist_ok=True); os.makedirs(O,exist_ok=True)
d=np.genfromtxt(T+'dispersion_dr4.csv',delimiter=',',skip_header=2,filling_values=np.nan); wl,bp,rp=d.T
f=lambda w,c: float(np.interp(w,wl[np.isfinite(c)],c[np.isfinite(c)]))
BB=[350,420,480,540,600,680]; RB=[640,700,760,820,880,940,1010]
BE=[(f(b,bp),f(a,bp)) for a,b in zip(BB[:-1],BB[1:])]; RE=[(f(a,rp),f(b,rp)) for a,b in zip(RB[:-1],RB[1:])]
BT=(9.,45.); RT=(8.,49.); GB=np.arange(9,45.); GR=np.arange(8,50.)
TR=T+'transits/'
def arr(col): # list<float>[60] with nulls removed beforehand
    v=col.combine_chunks() if isinstance(col,pa.ChunkedArray) else col
    return v.values.slice(v.offsets[0].as_py(),v.offsets[-1].as_py()-v.offsets[0].as_py()).to_numpy(zero_copy_only=False).reshape(len(v),-1)
def integ(C,x0,dx,y,e):   # cumulative trapezoid at position e (array index u)
    u=(e-x0)/dx; ok=(u>=0)&(u<=y.shape[1]-1); u=np.clip(u,0,y.shape[1]-1.0001); i=u.astype(int); r=np.arange(len(u)); t=u-i
    return C[r,i]+t*y[r,i]+0.5*t*t*(y[r,i+1]-y[r,i]),ok
def bands(x,y,er,edges,tot):
    x0=x[:,0].astype(float); dx=(x[:,-1]-x[:,0]).astype(float)/(x.shape[1]-1); y=np.nan_to_num(y.astype(float)); C=np.zeros(y.shape); C[:,1:]=np.cumsum(0.5*(y[:,1:]+y[:,:-1]),1)
    E=np.zeros(y.shape); E[:,1:]=np.cumsum(np.nan_to_num(er[:,1:].astype(float))**2,1); r=np.arange(len(x0)); out=[]; oks=[]; sig=[]
    for a,b in edges+[tot]:
        A,o1=integ(C,x0,dx,y,a); B,o2=integ(C,x0,dx,y,b); out.append(B-A); oks.append(o1&o2)
        ia=np.clip((a-x0)/dx,0,y.shape[1]-1).astype(int); ib=np.clip((b-x0)/dx,0,y.shape[1]-1).astype(int); sig.append(np.sqrt(np.maximum(E[r,ib]-E[r,ia],0)))
    xx=x0[:,None]+dx[:,None]*np.arange(y.shape[1]); m=(xx>=tot[0])&(xx<=tot[1]); s=(y*m).sum(1); cen=(y*m*xx).sum(1)/np.where(s==0,np.nan,s)
    # half-peak edge on the low side (BP: red cut-off, RP: blue cut-off)
    pk=np.where(m,y,-1).max(1); h=0.5*pk; ab=(y>=h[:,None])&m; i=np.argmax(ab,1); ii=np.maximum(i,1); y1=y[r,ii]; y0=y[r,ii-1]; ed=x0+dx*(ii-1+np.where(y1!=y0,(h-y0)/np.where(y1!=y0,y1-y0,1),0))
    return out,sig,oks,cen,ed,y[:,:3].mean(1),y[:,-3:].mean(1),x0,dx,np.median(er,1)
names=['source_id','transit_id','bp_obs_time','window_class','bp_gate','rp_gate','bp_ac_window_centre','bp_ac_ce','bp_ac_rate','rp_ac_ce','rp_ac_rate','bp_ccd_proc_flags','rp_ccd_proc_flags','bp_ccd_info_flags','rp_ccd_info_flags']
arrs=['bp_pseudo_wavelength','bp_flux','bp_flux_error','rp_pseudo_wavelength','rp_flux','rp_flux_error']
PT=[int(v) for v in sys.argv[1].split('/')] if len(sys.argv)>1 else [0,1]
for p in sorted(glob.glob(T+'sxp/*.parquet'))[PT[0]::PT[1]]:
    o=O+'b_'+os.path.basename(p)[19:]
    if os.path.exists(o): continue
    bn=os.path.basename(p)[19:21]; tt=pa.concat_tables([pq.read_table(f,columns=['transit_id','g']) for f in sorted(glob.glob(TR+f't_{bn}_*.parquet'))]); gg=tt['g'].to_numpy(zero_copy_only=False).astype(float); tid=tt['transit_id'].to_numpy(); L19=np.sort(tid[gg<19]); L18=np.sort(tid[gg<18]); del tt,gg,tid
    isin=lambda a,S: S[np.clip(np.searchsorted(S,a),0,len(S)-1)]==a
    pf=pq.ParquetFile(p,pre_buffer=False); R=[]; R2=[]; nin=0
    for b in pf.iter_batches(batch_size=8000,columns=names+arrs+['bp_masked_samples','rp_masked_samples']):
        nin+=len(b); t=pa.Table.from_batches([b]); ok=isin(t['transit_id'].to_numpy(),L19)
        for a in arrs: ok&=~t[a].is_null().to_numpy()
        t=t.filter(pa.array(ok)); 
        if not len(t): continue
        c={k:t[k] for k in names}
        for k in ('bp','rp'): 
            mv=t[k+'_masked_samples'].to_pylist(); c[k+'_nmask']=np.array([0 if v is None else len(v) for v in mv],np.int16)
        for k,ed,tot in (('bp',BE,BT),('rp',RE,RT)):
            q=bands(arr(t[k+'_pseudo_wavelength']),arr(t[k+'_flux']),arr(t[k+'_flux_error']),ed,tot)
            nn=[f'{k[0]}{i}' for i in range(len(ed))]+[k]
            for n,v,s,g in zip(nn,q[0],q[1],q[2]): c[n]=np.where(g,v,np.nan).astype(np.float32); c['e_'+n]=s.astype(np.float32)
            for n,v in zip(('cen','edge','bg0','bg1','x0','dx','ferr'),q[3:]): c[f'{k}_{n}']=v.astype(np.float32)
        R.append(pa.table(c)); q8=isin(t['transit_id'].to_numpy(),L18)
        if q8.any():
            t8=t.filter(pa.array(q8)); h={'sid':t8['source_id'],'tid':t8['transit_id']}
            for k,G in (('bp',GB),('rp',GR)):
                x=arr(t8[k+'_pseudo_wavelength']).astype(float); y=np.nan_to_num(arr(t8[k+'_flux']).astype(float)); dx=(x[:,-1]-x[:,0])/(x.shape[1]-1); u=(G[None,:]-x[:,:1])/dx[:,None]; ok2=(u>=0)&(u<=y.shape[1]-1); i=np.clip(u,0,y.shape[1]-1.001).astype(int); rr=np.arange(len(y))[:,None]; v=y[rr,i]+(u-i)*(y[rr,i+1]-y[rr,i]); v[~ok2]=np.nan
                h[k]=pa.FixedSizeListArray.from_arrays(pa.array(v.astype(np.float32).ravel()),len(G))
            R2.append(pa.table(h))
    r=pa.concat_tables(R); pq.write_table(r,o+'.tmp',compression='zstd'); os.rename(o+'.tmp',o); R2 and pq.write_table(pa.concat_tables(R2),O2+'g_'+os.path.basename(p)[19:],compression='zstd'); print(os.path.basename(o),nin,len(r),flush=True); del R,r; gc.collect()
print('BP edges',BE,'RP edges',RE)
