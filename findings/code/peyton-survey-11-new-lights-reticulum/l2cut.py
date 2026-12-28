"""Peyton Survey, round eleven: cutouts of places in Roman's single exposures (level 2, F146), read by byte ranges.
usage: l2cut.py LIST.pkl EXPOSURES.pkl HDR.pkl OUT.pkl THREADS HALF   (LIST: id, ra, dec; EXPOSURES: list of S3 keys of cal.asdf files)"""
import sys,os,io,re,struct,time,pickle,threading,warnings,numpy as np,concurrent.futures as cf
warnings.filterwarnings('ignore'); sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','data_release_1','code')); from pslib import s3get,s3list
import lz4.block,asdf
B='stpubdata'
def head(k):
    for n in range(4):
        try:
            h=s3get(B,k,(0,99999)); e=h.find(b'\n...\n'); y=h[:e if e>0 else None].decode('utf8','replace'); p=re.search(r's_region:\s*POLYGON ICRS\s+([-\d.\s]+)',y); st=re.search(r'\n\s+start_time: !time/time-1.4.0 (\S+)',y); s=re.search(r'\n  data: !core/ndarray-1.1.0\n    source: (\d+)\n    datatype: (\w+)',y); d=re.search(r'\n  dq: !core/ndarray-1.1.0\n    source: (\d+)',y)
            et=re.search(r'effective_exposure_time: ([\d.]+)',y); cv=re.search(r'conversion_megajanskys: ([-\d.eE+]+)',y)
            return k,dict(poly=[float(v) for v in p.group(1).split()] if p else None,start=st.group(1) if st else None,data=(int(s.group(1)),s.group(2)) if s else None,dq=int(d.group(1)) if d else None,exptime=float(et.group(1)) if et else None,conv=float(cv.group(1)) if cv else None)
        except Exception as ex:
            if n==3: return k,None
            time.sleep(1+n)
def inside(poly,ra,de,m=0.):
    r0,d0=np.mean(poly[::2]),np.mean(poly[1::2]); c=np.cos(np.radians(d0)); P=np.c_[(np.array(poly[::2])-r0)*c,np.array(poly[1::2])-d0]; X=np.c_[(np.asarray(ra)-r0)*c,np.asarray(de)-d0]; ok=np.ones(len(X),bool); A=np.sum(P[:,0]*np.roll(P[:,1],-1)-np.roll(P[:,0],-1)*P[:,1])
    for a,b in zip(P,np.roll(P,-1,0)): e=b-a; ok&=(np.sign(A)*(e[0]*(X[:,1]-a[1])-e[1]*(X[:,0]-a[0]))/np.hypot(*e)>m)
    return ok
def one(g):
    k,L=g; hd=HD[k]; R=[]
    try:
        w=s3get(B,k.replace('_cal.asdf','_wcs.asdf')); 
        with LK: af=asdf.open(io.BytesIO(w),lazy_load=False,memmap=False); W=af['roman']['wcs_l2']
        with LK: x,y=W.numerical_inverse(np.array([t.ra for t in L]),np.array([t.dec for t in L]),with_bounding_box=False)
        size=[s for a,s in s3list(B,k)[1] if a==k][0]; tail=s3get(B,k,(size-4000,size-1)); m=tail.rfind(b'#ASDF BLOCK INDEX'); idx=[int(v) for v in re.findall(rb'- (\d+)',tail[m:])] or [int(v) for v in re.findall(rb'\d+',tail[m:].split(b'---')[-1])]
        A={}
        for nm,src,dt,ny in (('data',hd['data'][0],{'float32':'<f4','float16':'<f2'}[hd['data'][1]],None),('dq',hd['dq'],'<u4',None)):
            o=idx[src]; b=s3get(B,k,(o,o+63)); hs=struct.unpack('>H',b[4:6])[0]; fl,comp,al,us,ds=struct.unpack('>I4sQQQ',b[6:38]); p=o+6+hs; it=np.dtype(dt).itemsize; row=4088*it; CH=1<<22
            need=sorted({c for v in y for c in range(max(0,int((round(float(v))-H)*row//CH)),min((ds-1)//CH,int((round(float(v))+H+1)*row//CH))+1)}); out={}; q=p
            for c in range(max(need)+1 if need else 0):
                n=struct.unpack('>I',s3get(B,k,(q,q+3)))[0]
                if c in need: out[c]=lz4.block.decompress(s3get(B,k,(q+4,q+3+n)))
                q+=4+n
            A[nm]=(out,it,row,CH,dt)
        def cut(nm,xi,yi):
            out,it,row,CH,dt=A[nm]; q=np.full((2*H+1,2*H+1),np.nan if nm=='data' else 0,'f4' if nm=='data' else 'u4')
            for r in range(yi-H,yi+H+1):
                if not 0<=r<4088: continue
                xa,xb=max(0,xi-H),min(4088,xi+H+1)
                if xb<=xa: continue
                s,e=r*row+xa*it,r*row+xb*it; z=b''.join(out[c][max(s,c*CH)-c*CH:min(e,(c+1)*CH)-c*CH] for c in range(s//CH,(e-1)//CH+1)); q[r-yi+H,xa-xi+H:xb-xi+H]=np.frombuffer(z,dt)
            return q
        for t,a,b_ in zip(L,np.atleast_1d(x),np.atleast_1d(y)):
            if not(-5<a<4093 and -5<b_<4093): continue
            xi,yi=int(round(float(a))),int(round(float(b_))); R.append((t.id,dict(key=k.split('/')[-1][:-9],start=hd['start'],x=float(a),y=float(b_),fx=float(a)-xi,fy=float(b_)-yi,data=cut('data',xi,yi),dq=cut('dq',xi,yi),conv=hd['conv'])))
        return R,None
    except Exception as ex: return R,(k,repr(ex)[:200])
if __name__=='__main__':
    LK=threading.Lock(); L=pickle.load(open(sys.argv[1],'rb')); E=pickle.load(open(sys.argv[2],'rb')); H=int(sys.argv[6]); t0=time.time()
    HD=pickle.load(open(sys.argv[3],'rb')) if os.path.exists(sys.argv[3]) else {}
    todo=[k for k in E if k not in HD]
    if todo:
        with cf.ThreadPoolExecutor(24) as ex: HD.update({k:h for k,h in ex.map(head,todo) if h})
        pickle.dump(HD,open(sys.argv[3],'wb')); print('headers',len(HD),round(time.time()-t0),'s',flush=True)
    G=[]
    for k in E:
        if k in HD and HD[k]['poly']:
            q=inside(HD[k]['poly'],L.ra.values,L.dec.values,.0002)
            if q.any(): G.append((k,list(L[q].itertuples())))
    print(len(L),'places,',len(G),'exposures,',sum(len(g[1]) for g in G),'cutouts',flush=True); O={}; F=[]
    with cf.ThreadPoolExecutor(int(sys.argv[5])) as ex:
        for n,(R,e) in enumerate(ex.map(one,G)):
            for i,o in R: O.setdefault(i,[]).append(o)
            if e: F.append(e)
            if n%100==99: print(n+1,'of',len(G),round(time.time()-t0),'s failed',len(F),F[-1:],flush=True)
    pickle.dump(O,open(sys.argv[4],'wb'),protocol=5); print('DONE',len(O),'places',sum(map(len,O.values())),'cutouts, failed',len(F),F[:2],round(time.time()-t0),'s',flush=True)
