"""Analysis following the observation of strong stationary interlopers in holdA.py.
This is a diagnostic. Use the original blind-search image processing unaltered.
"""
from holdA import *
from images14 import create,project
def evaluate(tag,frac=.125):
    d=pd.read_csv(work/'aligned.csv');ref=d[~d.long].iloc[0]
    A=d[(~d.long)&(d.source==tag)].sort_values('mjd')
    first,second=tag==tags[0],tag==tags[1]
    assert first or second
    n=len(A)
    if second:
        f=inpre();rho=f.rho.unique()
        coord=f[['ra','de']].values.reshape(len(rho),n,2)
    else:
        rho=np.array([0]);coord=A[['ra','de']].values[None,:,:]
    k=len(rho);D=offsets(frac);L=len(D)
    cen=coord.mean(axis=(0,1));c=3600*np.cos(np.radians(cen[1]));r0=(coord-cen)*[c,3600.]
    reverse=2*r0.mean(axis=1)[:,None,:]-r0
    fixed=np.repeat(r0.mean(axis=1)[:,None,:],n,axis=1)
    z,g,W,qa=create(tag)
    M,ss=project(z,g,qa)
    # Keep the same moving-sky mask for all translated and null paths.
    for j in (0,3,6,9):
        g[j:j+3]&=g[j:j+3].sum(0)>=2
    del z
    loc=W.all_world2pix(cen+D/[c,3600.],0)
    J=np.linalg.inv(W.pixel_scale_matrix*3600.)
    u=W.all_world2pix(cen+np.array([[.2,0],[0,.2]])/[c,3600.],0)
    J=(u-loc[0]).T/.2
    assert np.abs(W.all_world2pix(cen+(D[::91]+[1,1])/[c,3600.],0)-loc[::91]-(J@[1,1])).max()<.002
    S=np.zeros((3,k,L),'f4');N=np.zeros_like(S,'u1');P=N.copy();B=N.copy()
    per=np.zeros((3,k,n))
    for j,r in enumerate(A.itertuples()):
        for m,grid in enumerate((r0,reverse,fixed)):
            for h,a in enumerate(grid[:,j]):
                # The search is expressed in first-exposure WCS of each visit.
                shift=J@a
                x=loc[:,0]+shift[0];y=loc[:,1]+shift[1]
                v=map_coordinates(M[j],[y,x],order=1,mode='constant',cval=0)
                ok=map_coordinates(g[j].view('u1'),[y,x],order=0,mode='constant',cval=0)>0
                S[m,h]+=np.where(ok,np.clip(v,-5,5),0)
                N[m,h]+=ok;P[m,h]+=ok&(v>0);B[m,h]+=ok&(v>=2)
                per[m,h,j]=v[0] if ok[0] else np.nan
    q=[]
    for m,name in enumerate(['forward','reverse','static']):
        stop=k
        good=(N[m,:stop]==n)
        anyvalid=good.any(0)
        A=np.where(good,S[m,:stop]/np.sqrt(n),-np.inf)
        h=A.argmax(0);ii=np.arange(L);top=A[h,ii]
        assert anyvalid[0],N[m,:,0]
        stat=top[1:][anyvalid[1:]]
        q.append(dict(tag=tag,mode=name,rho=rho[h[0]],score=top[0],median=np.median(stat),q99=np.quantile(stat,.99),best=stat.max(),ge=(stat>=top[0]).sum(),N=len(stat),pos=P[m,h[0],0],high=B[m,h[0],0]))
        print(q[-1],flush=True)
        print('frames',np.round(per[m,h[0]],3),flush=True)
        np.savez_compressed(work/('diff%d-'%(int(second))+name+'.npz'),east=D[:,0].astype('f4'),north=D[:,1].astype('f4'),idx=h.astype('u1'),score=top.astype('f4'),pos=P[m,h,ii],high=B[m,h,ii],per=per[m],rho=rho)
    return q
if __name__=='__main__':
    rows=evaluate(tags[1])+evaluate(tags[0])
    pd.DataFrame(rows).to_csv(work/'holdout_difference.csv',index=False)
