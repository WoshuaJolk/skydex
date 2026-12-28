"""Sudden infrared glow search, fast version. usage: scan.py NPROC PIXEL [PIXEL...] | scan.py NPROC @file   (HEALPix order 5, nested, ICRS)
Same rule and output as scan0.py (26 Dec 2026): 2010 colour |W1-W2|<.12, 8.2<W1<13.5, >=12 visits of >=5 exposures. A = W2 rise of the best mean of 3 visits in a row over the faintest such mean. A>m, colour change>c and redder than 2010 by c; m,c = .10,.05 at W2<=11.5, .15,.09 at 12.5, .25,.15 at 13.5.
Writes R<PIXEL>.pkl (one row per star) and D<PIXEL>.pkl (visits of stars that pass; SAVEALL=1 keeps all stars). Needs listing.pkl from listing.py."""
import pyarrow as pa,pyarrow.compute as pc,pyarrow.parquet as pq,requests,time,sys,os,io,struct,pickle,pandas as pd,numpy as np
from multiprocessing import Pool
from concurrent.futures import ThreadPoolExecutor
H='https://nasa-irsa-wise.s3.us-west-2.amazonaws.com/';C='mjd w1mpro w2mpro cc_flags allwise_cntr w1mpro_allwise w2mpro_allwise'.split();TAIL=200_000;NT=int(os.environ.get('NT',12));S=None;L=None
def get(k,a,b):
    global S
    if S is None:S=requests.Session();S.mount('https://',requests.adapters.HTTPAdapter(pool_maxsize=64))
    for i in range(8):
        try:
            r=S.get(H+k,headers={'Range':f'bytes={a}-{b-1}'},timeout=60)
            if r.status_code==206 and len(r.content)==b-a:return r.content
            e=r.status_code
        except requests.RequestException as x:e=x
        time.sleep(.5*2**i)
    raise IOError(f'{k} {a}-{b}: {e}')
class Sparse(io.RawIOBase):
    "file object that holds only the downloaded byte ranges"
    def __init__(s,size,parts):s.n=size;s.p=sorted(parts);s.o=0
    def readable(s):return True
    def seekable(s):return True
    def tell(s):return s.o
    def seek(s,o,w=0):s.o=o if w==0 else s.o+o if w==1 else s.n+o;return s.o
    def read(s,n=-1):
        if n<0:n=s.n-s.o
        n=min(n,s.n-s.o)
        for a,b in s.p:
            if a<=s.o and s.o+n<=a+len(b):r=b[s.o-a:s.o-a+n];s.o+=n;return r
        raise IOError(f'range {s.o}+{n} was not downloaded')
def tail(f):
    y,k,n=f;a=max(0,n-TAIL);b=get(k,a,n);m=struct.unpack('<I',b[-8:-4])[0]+8
    if m>len(b):a=n-m;b=get(k,a,n)
    M=pq.ParquetFile(Sparse(n,[(a,b)])).metadata;J=[]
    for g in range(M.num_row_groups):
        r=M.row_group(g)
        for i in range(r.num_columns):
            c=r.column(i)
            if c.path_in_schema in C:s=min(x for x in(c.dictionary_page_offset,c.data_page_offset) if x);J.append((s,s+c.total_compressed_size))
    J.sort();Q=[]
    for s,e in J:
        if Q and s-Q[-1][1]<150_000:Q[-1][1]=max(e,Q[-1][1])
        else:Q.append([s,e])
    return (a,b),[(k,s,e) for s,e in Q]
def decode(n,parts):
    F=pq.ParquetFile(Sparse(n,parts));R=[]
    for g in range(F.metadata.num_row_groups):
        T=F.read_row_group(g,columns=C,use_threads=False);a,b=T['w1mpro_allwise'],T['w2mpro_allwise'];k=pc.and_(pc.and_(pc.greater(a,8.2),pc.less(a,13.5)),pc.less(pc.abs(pc.subtract(a,b)),.12))
        k=pc.and_(k,pc.starts_with(T['cc_flags'],'00'));T=T.filter(k).select([c for c in C if c!='cc_flags']);T=T.filter(pc.and_(pc.is_valid(T['w1mpro']),pc.is_valid(T['w2mpro'])))
        R.append([T['allwise_cntr'].cast(pa.int64()).to_numpy()]+[T[c].to_numpy() for c in('mjd','w1mpro','w2mpro','w1mpro_allwise','w2mpro_allwise')])
    return R
def med(x,o0,st,n):
    "median of x in groups; groups are runs [st,st+n) after sorting by group id g"
    g=np.repeat(np.arange(len(n)),n);x=x[o0];x=x[np.lexsort((x,g))];return (x[st+(n-1)//2]+x[st+n//2])/2
def exposures(P):
    fs=L[P];assert len({f[0] for f in fs})==11,f'{P}: years missing'
    R=[]
    for q0 in range(0,len(fs),11): # in chunks, so that fields near the ecliptic poles (up to 89 files) don't fill the memory
        f11=fs[q0:q0+11]
        with ThreadPoolExecutor(NT) as e:
            T=list(e.map(tail,f11));J=[(i,)+j for i,t in enumerate(T) for j in t[1]];B=list(e.map(lambda j:(j[0],j[2],get(*j[1:])),J))
        for i,f in enumerate(f11):R+=decode(f[2],[T[i][0]]+[(a,b) for q,a,b in B if q==i])
        del B,T
    return [np.concatenate(c) for c in zip(*R)]
def label(mjd):
    "visit number of each exposure. Bug fix 1 (26 Dec 2026): visits are split at gaps of more than 20 days in the whole field; the old fixed 91.3 day bins cut some visits in two, and a fragment of 5 bad exposures then counted as a visit. Fields without such gaps (near the ecliptic poles, runs over 60 days) keep the fixed bins."
    d=np.unique(np.floor(mjd));g=np.r_[0,np.cumsum(np.diff(d)>20)];z=np.flatnonzero(np.r_[True,np.diff(d)>20]);e=np.r_[z[1:]-1,len(d)-1]
    if (d[e]-d[z]).max()>60:return np.floor((mjd-56600)/91.3).astype(int)
    return g[np.searchsorted(d,np.floor(mjd))]
def visits(P):
    k,mjd,w1,w2,W1,W2=exposures(P);v=label(mjd);o=np.lexsort((v,k));k,v=k[o],v[o]
    st=np.flatnonzero(np.r_[True,(k[1:]!=k[:-1])|(v[1:]!=v[:-1])]);n=np.diff(np.r_[st,len(k)])
    D=pd.DataFrame(dict(allwise_cntr=k[st],v=v[st],n=n,mjd=med(mjd,o,st,n),d1=med(w1-W1,o,st,n),d2=med(w2-W2,o,st,n),W1=W1[o][st],W2=W2[o][st]));return D[D.n>=5].reset_index(drop=True)
def judge(D):
    D=D.copy();D['bin']=(D.W2*2).round()/2;D['c']=D.d2-D.d1
    for c in('d1','d2','c'):D[c]-=D.groupby(['v','bin'])[c].transform('median')
    D=D.sort_values(['allwise_cntr','mjd'],kind='stable');k=D.allwise_cntr.values;st=np.flatnonzero(np.r_[True,k[1:]!=k[:-1]]);n=np.diff(np.r_[st,len(k)]);d,c,m,W1,W2=(D[x].values for x in('d2','c','mjd','W1','W2'))
    z=lambda x:np.r_[(x[:-2]+x[1:-1]+x[2:])/3,0,0]
    Z,Y=z(d),z(c);keep=n>=12;st,n=st[keep],n[keep];own=np.repeat(np.arange(len(n)),n-2);i=np.concatenate([np.arange(a,a+b-2) for a,b in zip(st,n)]) if len(n) else np.zeros(0,int)
    s2=np.r_[0,np.cumsum(n-2)][:-1].astype(int);lo=i[np.lexsort((Z[i],own))][s2] if len(n) else i
    mx=lambda x:np.maximum.reduceat(x[i],s2);mn=lambda x:np.minimum.reduceat(x[i],s2)
    R=pd.DataFrame(dict(cntr=k[st],visits=n,b2=Z[lo],f2=mx(Z),bc=Y[lo],cr=mx(Y)-mn(Y),mjd=m[lo+1],W1=W1[st],W2=W2[st]))
    m=np.interp(R.W2,[11.5,12.5,13.5],[.10,.15,.25]);cc=np.interp(R.W2,[11.5,12.5,13.5],[.05,.09,.15]);R['hit']=(R.f2-R.b2>m)&(R.cr>cc)&(R.bc<-cc)&(R.b2<-.5*m);return D,R
def pixel(P):
    global L
    if L is None:L=pickle.load(open('listing.pkl','rb'))
    if os.path.exists(f'R{P}.pkl'):return P,0,''
    try:V=visits(P);D,R=judge(V)
    except Exception as e:return P,-1,repr(e)[:200]
    if os.environ.get('SAVEALL'):V.to_pickle(f'V{P}.pkl')
    D[D.allwise_cntr.isin(R.cntr[R.hit])].to_pickle(f'D{P}.pkl');R.to_pickle(f'R{P}.tmp');os.rename(f'R{P}.tmp',f'R{P}.pkl');return P,len(R),''
if __name__=='__main__':
    t=time.time();a=sys.argv[2:]
    if a[0][0]=='@':a=open(a[0][1:]).read().split()
    with Pool(int(sys.argv[1]),maxtasksperchild=30) as p:
        for P,n,e in p.imap_unordered(pixel,map(int,a)):print(P,n,'%.0f s'%(time.time()-t),e,flush=True)
