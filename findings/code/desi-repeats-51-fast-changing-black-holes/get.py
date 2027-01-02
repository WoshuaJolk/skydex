import sys;sys.path.insert(0,'.')
import fcol,numpy as np,concurrent.futures as cf,multiprocessing as mp,time,os
a=np.load('data/obs.npy',mmap_mode='r'); s=np.load('data/sel.npz')['obs']
a=np.array(a[s]); N=len(a); NB=[2751,2326,2881]; W=sum(NB)
F='data/flux.npy';I='data/ivar.npy'
# offsets relative to start of B_WAVELENGTH data (from the reference layout)
R=2180160; OFF=[(2206080-R,7712640-R,2751),(79274880-R,83931840-R,2326),(144452160-R,150217920-R,2881)]
keyf=a['TILEID'].astype(np.int64)*10+a['PETAL_LOC']; 
def work(args):
    w,nw=args; fl=np.load(F,mmap_mode='r+');iv=np.load(I,mmap_mode='r+')
    u=[k for q,k in enumerate(np.unique(keyf)) if q%nw==w]; order=np.argsort(keyf); sk=keyf[order]
    def one(k):
        rows=order[np.searchsorted(sk,k):np.searchsorted(sk,k,'right')]; t,p=k//10,k%10
        try:
            n=int(a['LASTNIGHT'][rows[0]]); key=f'dr1/spectro/redux/iron/tiles/cumulative/{t}/{n}/coadd-{p}-{t}-thru{n}.fits'
            h=fcol.hdus(key,10**9,'EXP_FIBERMAP')
            _,hf,df=h[1]; _,he,de=h[2]
            fm=np.frombuffer(fcol.rng(key,df,df+hf['NAXIS1']*hf['NAXIS2']),dtype=np.uint8).reshape(hf['NAXIS2'],-1)[:,:8].copy().view('>i8').ravel()
            assert hf['TTYPE1']=='TARGETID' and hf['NAXIS2']==500
            e=de+(he['NAXIS1']*he['NAXIS2']+2879)//2880*2880+2880
            hb=fcol.rng(key,e-2880,e).decode('latin1'); assert "B_WAVELENGTH" in hb and hb.rstrip().endswith('END'),'hdr'
            for r in rows:
                ix=int(np.where(fm==a['TARGETID'][r])[0][0]); c=0
                for o1,o2,n_ in OFF:
                    fl[r,c:c+n_]=np.frombuffer(fcol.rng(key,e+o1+ix*n_*4,e+o1+(ix+1)*n_*4),'>f4')
                    iv[r,c:c+n_]=np.frombuffer(fcol.rng(key,e+o2+ix*n_*4,e+o2+(ix+1)*n_*4),'>f4'); c+=n_
            return None
        except Exception as x: return (int(k),repr(x)[:150])
    with cf.ThreadPoolExecutor(48) as ex: return [x for x in ex.map(one,u) if x]
if __name__=='__main__':
    lim=int(sys.argv[1]) if len(sys.argv)>1 else None
    if lim:
        u=np.unique(keyf)[::max(1,len(np.unique(keyf))//lim)]; m=np.isin(keyf,u); keyf[~m]=-1
    for f in(F,I): np.lib.format.open_memmap(f,mode='w+',dtype='f4',shape=(N,W))
    if lim:
        keep=np.where(keyf>=0)[0]; a=a[keep]; keyf=keyf[keep]
    t=time.time(); nw=4
    with mp.Pool(nw) as p: bad=sum(p.map(work,[(w,nw) for w in range(nw)]),[])
    print(N,'failed files',len(bad),bad[:5],round(time.time()-t,1))
    f=np.load(F,mmap_mode='r'); q=np.arange(min(N,len(a)))[:3000]; print('ratio r-band flux/FIBERFLUX_R',np.nanpercentile(f[q,2751:5077].mean(1)/(a['FIBERFLUX_R'][q]*1e-9*3631e-23*3e18/6400**2/1e-17),[5,50,95]))
