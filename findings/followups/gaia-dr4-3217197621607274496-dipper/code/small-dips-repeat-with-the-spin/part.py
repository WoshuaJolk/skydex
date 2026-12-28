import io,contextlib
with contextlib.redirect_stdout(io.StringIO()):
    from robust import *
y=d[d.sector==98].sort_values('mjd');y=y[y.background<y.background.median()*2.5];tt=y.mjd.values
b=hpf(grid(tt,y.background.values/np.median(y.background))[1],2,-9,9);r=hpf(grid(tt,y.reference_pixels.values)[1],2,-9,9);k=np.isfinite(q)&np.isfinite(b)&np.isfinite(r)
print('n',k.sum(),'corr star-background %.2f star-reference %.2f; size sd star %.4f ref %.4f bg %.3f'%(np.corrcoef(q[k],b[k])[0,1],np.corrcoef(q[k],r[k])[0,1],q[k].std(),r[k].std(),b[k].std()))
A=np.c_[b,r,b*r,b**2,np.ones(len(b))];c=np.linalg.lstsq(A[k],q[k],rcond=None)[0];rep('after removing background and reference pixels',q-A@c)
rep('reference pixels',r);rep('background',b)
