from fixed44 import *
fold=Path('.')
stage=Path('grids');stage.mkdir(exist_ok=True)
def scan(region,band='r'):
    q=pd.read_csv(fold/(region+'-grid.csv'))
    q=q[q.band.eq(band)]
    grid=offsets(region)
    a=pd.read_csv(fold/'measurements.csv')
    a=a[a.source.eq(region+'-'+band)].copy()
    q=q[q.key.isin(a.key)]
    a['band']=band
    refs=a.drop_duplicates(['band','hdu']).set_index(['band','hdu']).ref
    # Fixed sky translations, widely spaced perpendicular to the predictions.
    if region=='previous':
        j,k=np.mgrid[-1:2,-20:21].reshape(2,-1);sh=np.c_[j*226.-k*.28,j*8.+k*8.]
    else:
        j,k=np.mgrid[-8:9,-14:15].reshape(2,-1);sh=np.c_[j*31.+k*.55,k*4.1-j*4.0]
    sh=sh[np.argsort(norm(sh))]
    np.savetxt(fold/(region+'-translations.csv'),sh,delimiter=',')
    for r in q.itertuples():
        if not path(r).exists():continue
        ref=refs.at[(band,r.hdu)] if region=='previous' else ('c4d_250506_064522' if band=='r' else 'c4d_250504_080254')
        temp=imgdir/(ref+'-'+str(r.hdu)+'.fits')
        if not temp.exists():continue
        out=stage/(r.key+'-'+str(r.hdu)+'.bin')
        if out.exists():continue
        try:
            with fitsio.FITS(str(temp),'r') as f,fitsio.FITS(str(path(r)),'r') as g:
                d,s,tpl,w,p,m=diff(f,g,1,idx=1)
        except Exception as e:print('bad',r.key,repr(e),flush=True);continue
        delta=grid@np.array([[r.me,r.mn],[r.se,r.sn]])
        o=np.array([r.pra,r.pde]);F=1/np.array([np.cos(np.deg2rad(r.pde))*3600.,3600.])
        # Exact TPV zero and local, 2nd-order correction over each long scan.
        zero=w.all_world2pix(o+sh*F,0)
        field=np.empty((len(sh),len(grid)),'i1')
        good=np.isfinite(d)&(tpl!=0.)&(abs(tpl*m['ratio'])<3800.)&(abs(s)<3800.)
        good=ndi.minimum_filter(good.astype('u1'),9,mode='constant')
        sd=mad(d[::7,::8][good[::7,::8]>0]);med=np.nanmedian(d[::7,::8][good[::7,::8]>0])
        for start in range(0,len(sh),6):
            trials=(o+(sh[start:start+6,None,:]+delta[None,:,:])*F).reshape(-1,2)
            pix=w.all_world2pix(trials,0,tolerance=1e-4,quiet=True)
            values=ndi.map_coordinates(d,pix[:,::-1].T,order=1,cval=0.)
            ok=ndi.map_coordinates(good,pix[:,::-1].T,order=0,cval=0.)==1
            x=np.where(ok,np.clip(np.rint((values-med)*16./sd),-126,126),-128).astype('i1')
            field[start:start+6]=x.reshape(-1,len(grid))
        m.update(key=r.key,hdu=r.hdu,ref=ref,med=med,sd=sd,nominal=zero[0].tolist(),shape=field.shape,coverage=float(np.mean(field[0]!=-128)))
        (fold/(out.stem+'.json')).write_text(json.dumps(m,default=float))
        field.tofile(out)
        print('processed',region,band,r.key,r.hdu,round(m['coverage'],2),round(m['depth'],2),flush=True)
def combine(region,band='r'):
    q=pd.read_csv(fold/(region+'-grid.csv'))
    q=q[q.band.eq(band)]
    grid=offsets(region)
    sh=np.loadtxt(fold/(region+'-translations.csv'),delimiter=',')
    rs=[]
    for date,v in q.groupby('date'):
        n=0
        for r in v.itertuples():
            f=stage/(r.key+'-'+str(r.hdu)+'.bin')
            if not f.exists():continue
            b=np.memmap(f,'i1',mode='r',shape=(len(sh),len(grid)))
            if n==0:V=np.zeros(b.shape,'f4');C=np.zeros(b.shape,'i1')
            V+=np.where(b!=-128,np.clip(b,-96,96),0);C+=b!=-128;n+=1
        if n>0:
            V/=np.maximum(1,C)*16;V[C==0]=np.nan;rs.append((date,V))
    if not rs:return
    V=np.zeros_like(rs[0][1]);C=np.zeros_like(V,dtype='i1');pos=C.copy()
    for date,b in rs:
        V+=np.nan_to_num(b);C+=np.isfinite(b);pos+=b>0
    score=V/np.sqrt(np.maximum(1,C));score[C<max(2,np.ceil(len(rs)*.65))]=np.nan
    k=np.nanargmax(score[0])
    out=pd.DataFrame(dict(u=grid[:,0],v=grid[:,1],score=score[0],n=C[0],pos=pos[0],**{d:r[0] for d,r in rs}))
    out.to_csv(fold/(region+'-'+band+'-scores.csv.gz'),index=False)
    val=np.nanmax(score,axis=1);neg=np.nanmin(score,axis=1)
    print(region,band,len(rs),'best',np.round(out.iloc[k].values,3),'negative',round(neg[0],3),'controls',np.sum(np.isfinite(val[1:])),np.sum(val[1:]>=val[0]),np.nanmax(val[1:]),np.nanmin(neg[1:]),flush=True)
    pd.DataFrame(dict(u=sh[:,0],v=sh[:,1],positive=val,negative=neg)).to_csv(fold/(region+'-'+band+'-peaks.csv'),index=False)

def offsets(region):
    n,m=(651,15) if region=='previous' else (51,6)
    return np.mgrid[-n:n+1,-m:m+1].reshape(2,-1).T*.16
if __name__=='__main__':
    for k in ['early','previous']:
        scan(k)
        combine(k)
