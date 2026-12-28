from solar import *
import sys,time
fn=c.CDLL('./quads.so').combine
iv=np.ctypeslib.ndpointer(dtype='int32',flags='C_CONTIGUOUS')
fn.argtypes=[c.c_int,iv,double,iv,double,iv,c.c_int];fn.restype=c.c_int
def form(d,q):
    out=np.empty((2500000,6),'i4')
    n=fn(len(q),np.ascontiguousarray(q[['i','j','k']].values,dtype='i4'),np.ascontiguousarray(q.z.values,dtype='f8'),np.ascontiguousarray(d.ep.values,dtype='i4'),np.ascontiguousarray(d.mjd.values,dtype='f8'),out,len(out))
    if n<0:raise RuntimeError(n)
    return out[:n].copy()
if __name__=='__main__':
    p=Path(sys.argv[1]);d=pd.read_parquet(p/'input.parquet')
    for s in [1,-1]:
        t=time.monotonic()
        q=pd.read_parquet(p/('tri%d.parquet'%s))
        z=form(d,q);file=p/('quad%d.npy'%s)
        if file.exists():
            old=np.load(file)
            print('compare',len(old),len(z),len(set(map(tuple,old[:,:4]))^set(map(tuple,z[:,:4]))))
        else:np.save(file,z)
        print(s,len(z),round(time.monotonic()-t,2))
