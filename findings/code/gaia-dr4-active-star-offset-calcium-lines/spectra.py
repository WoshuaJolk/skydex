#!/usr/bin/env python3
"""Measures the shifts in stars.csv from Gaia DR4 mean RVS spectra. Needs numpy, scipy and pyarrow.
Downloads only the piece of ESA's bulk files that holds each star: one connection, one request a second, about 1.2 MB and 2.5 s a star.
  python3 spectra.py 10          ten random stars, compared with stars.csv
  python3 spectra.py all         every star (about 75 minutes), writes remeasured.csv and spectra.npz (for second.py) in the current folder
Method: each spectrum is a quadratic continuum plus a scaled, rotated and shifted template. Templates (templates.csv) are averages of 3 to 8
bright, slowly rotating dwarfs. Template temperature and rotation are chosen with the calcium lines cut (0.8 nm each side), then kept."""
import csv,http.client,pathlib,struct,sys,time,urllib.request
import numpy as np,pyarrow as pa
from scipy.interpolate import CubicSpline

HOST="cdn.gea.esac.esa.int"; ROOT="/Gaia/gdr4/Spectroscopy/RvsMeanSpectrum/"
conn=None; stats=dict(req=0,bytes=0)
def get(path,a,b):
    """bytes a..b inclusive; a<0 = suffix"""
    global conn
    for k in range(4):
        try:
            if conn is None: conn=http.client.HTTPSConnection(HOST,timeout=60)
            conn.request("GET",ROOT+path,headers={"User-Agent":"archive-scout/1.0","Accept-Encoding":"identity","Range":f"bytes={a}-{b}" if a>=0 else f"bytes={a}"})
            r=conn.getresponse(); d=r.read()
            if r.status in(429,503): raise SystemExit(f"STOP {r.status}")
            if r.status!=206: raise RuntimeError(r.status)
            stats["req"]+=1; stats["bytes"]+=len(d); return d
        except (OSError,http.client.HTTPException) as e:
            conn=None; time.sleep(3*(k+1))
    raise RuntimeError("failed "+path)

class R:
    def __init__(s,b,p=0): s.b=b;s.p=p
    def u(s):
        r=sh=0
        while True:
            c=s.b[s.p];s.p+=1;r|=(c&127)<<sh;sh+=7
            if c<128: return r
    def z(s): n=s.u(); return (n>>1)^-(n&1)
    def val(s,t):
        if t==1: return True
        if t==2: return False
        if t==3: s.p+=1; return s.b[s.p-1]
        if t in(4,5,6): return s.z()
        if t==7: s.p+=8; return struct.unpack("<d",s.b[s.p-8:s.p])[0]
        if t==8: n=s.u(); s.p+=n; return s.b[s.p-n:s.p]
        if t in(9,10):
            h=s.b[s.p];s.p+=1;n=h>>4;e=h&15
            if n==15:n=s.u()
            if e in(1,2):
                o=[s.b[s.p+i]==1 for i in range(n)];s.p+=n;return o
            return [s.val(e) for _ in range(n)]
        if t==12: return s.struct()
        raise ValueError(t)
    def struct(s):
        o={};f=0
        while True:
            h=s.b[s.p];s.p+=1
            if h==0: return o
            d=h>>4;t=h&15;f=f+d if d else s.z(); o[f]=s.val(t)
def rle(b,p,end,bw,n):
    out=np.zeros(n,np.int64);i=0;r=R(b,p)
    while i<n and r.p<end:
        h=r.u()
        if h&1:
            c=(h>>1)*8;nb=(h>>1)*bw;bits=np.unpackbits(np.frombuffer(b[r.p:r.p+nb],np.uint8),bitorder="little");r.p+=nb
            v=bits.reshape(-1,bw)@(1<<np.arange(bw));k=min(c,n-i);out[i:i+k]=v[:k];i+=k
        else:
            c=h>>1;nb=(bw+7)//8;v=int.from_bytes(b[r.p:r.p+nb],"little");r.p+=nb;out[i:i+c]=v;i+=c
    return out
def unz(d,n): return pa.Codec("zstd").decompress(d,decompressed_size=n).to_pybytes()
def page(b,p=0):
    """returns header dict, raw uncompressed payload, next position"""
    r=R(b,p);h=r.struct();d=b[r.p:r.p+h[3]]; return h,d,r.p+h[3]
def footer(tail,size):
    n=struct.unpack("<I",tail[-8:-4])[0]; return R(tail,len(tail)-8-n).struct()
L=[l.split() for l in urllib.request.urlopen(urllib.request.Request("https://"+HOST+ROOT+"_data_file_sizes.txt",headers={"User-Agent":"archive-scout/1.0"}),timeout=60).read().decode().splitlines() if "region=" in l]
reg={}
for p,s in L:
    r=p.split("region=")[1].split("/")[0]; b=int(r[0],16); n=0
    for c in r[1:]: n=n*4+int(c)
    lv=len(r)-1; step=4**(12-lv)*2**35; lo=(b*4**lv+n)*step; reg.setdefault((lo,lo+step),[]).append((p[2:],int(s)))
keys=sorted(reg)
foot={}
last=0
def polite(p,a,b):
    global last
    w=1.0-(time.time()-last)
    if w>0: time.sleep(w)
    last=time.time(); return get(p,a,b)
def sid(x): return struct.unpack("<q",x)[0]
def ft(p,s):
    if p not in foot:
        N=40000; t=polite(p,-N,0); f=footer(t,s); o=[]
        for G in f[4]:
            c={x[3][3][0].decode():x for x in G[1]}; st=c["source_id"][3][12]
            oi=lambda n:[(l[1],l[2],l[3]) for l in R(t,c[n][4]-(s-N)).struct()[1]]
            o.append(dict(lo=sid(st.get(6,st.get(2))),hi=sid(st.get(5,st.get(1))),n=G[3],sid=(c["source_id"][3][9],c["source_id"][3][7]),flux=oi("flux"),comb=oi("combination_method")))
        foot[p]=o
    return foot[p]
def ids_of(p,g):
    b=polite(p,g["sid"][0],g["sid"][0]+g["sid"][1]-1); q=0; out=[]
    while q<len(b):
        h,pl,q=page(b,q)
        if h[1]!=0: continue
        u=unz(pl,h[2]); n=h[5][1]; ln=struct.unpack("<I",u[:4])[0]; out.append(np.frombuffer(u[4+ln:],"<i8"))
    return np.concatenate(out)
def flux_of(p,g,row):
    k=max(i for i,l in enumerate(g["flux"]) if l[2]<=row); off,sz,fr=g["flux"][k]; b=polite(p,off,off+sz-1); h,pl,_=page(b); u=unz(pl,h[2])
    q=4+struct.unpack("<I",u[:4])[0]; q+=4+struct.unpack("<I",u[q:q+4])[0]; v=np.frombuffer(u[q:],"<f4"); assert len(v)%961==0,len(v)
    return v.reshape(-1,961)[row-fr].astype(float)
C=299792.458; W=846+0.025*np.arange(961); CA=np.array([850.035,854.444,866.452])   # vacuum nm
DV=C*0.025/858.0   # km/s per pixel near the middle
GOOD=(W>847.0)&(W<869.0)
dist=np.min(np.abs(W[:,None]-CA[None]),axis=1)
MASK=dict(ALL=GOOD,NOCORE=GOOD&(dist>0.06),NOCA=GOOD&(dist>0.8),CAONLY=GOOD&(dist<=0.8))
X=(W-858)/12; P=np.stack([np.ones_like(X),X,X**2])
SIG=VS=np.array([0,8,15,20,25,30,40,50,65,80.])   # rotation grid, km/s
VG=np.arange(-40,40.1,4)
def chi(T,k,v,y,w):
    A=np.vstack([P,T.at(k,v)]); M=(A*w)@A.T; b=(A*w)@y
    return float((w*y*y).sum()-b@np.linalg.solve(M,b))
def fitv(T,y,e,mask,kfix=None):
    """returns v, err, sigma index. Width found on the same pixels."""
    ok=mask&np.isfinite(y)&np.isfinite(e)&(e>0); w=np.where(ok,1/np.where(ok,e,1)**2,0.); y=np.where(ok,y,0.)
    v=0.
    for _ in range(2):
        ks=range(len(SIG)) if kfix is None else [kfix]
        k=min(ks,key=lambda k:chi(T,k,v,y,w))
        c=np.array([chi(T,k,u,y,w) for u in VG]); j=int(np.argmin(c)); v=VG[j]
        for h in(2.,.5,.1):
            c=[chi(T,k,v+u,y,w) for u in(-h,0,h)]; d=c[0]-2*c[1]+c[2]
            if d<=0: break
            v+=np.clip(0.5*h*(c[0]-c[2])/d,-3*h,3*h)
    dof=ok.sum()-6; c0=chi(T,k,v,y,w); h=0.5; cur=(chi(T,k,v+h,y,w)+chi(T,k,v-h,y,w)-2*c0)/h**2
    s2=max(c0/dof,1e-9); err=np.sqrt(2*s2/cur) if cur>0 else np.nan
    if abs(v)>=40: v=np.nan
    return v,err,k,c0/dof
def rot(t,vs,eps=0.6):
    if vs<=0: return t
    f=10; lx=np.log(W); gl=np.linspace(lx[0],lx[-1],961*f); dv=(gl[1]-gl[0])*C; x=np.interp(gl,lx,t)
    n=int(vs/dv); z=np.arange(-n,n+1)*dv/vs; k=2*(1-eps)*np.sqrt(np.clip(1-z*z,0,1))+np.pi*eps/2*(1-z*z); k/=k.sum()
    return np.interp(lx,gl,np.convolve(np.pad(x,n,mode="edge"),k,"valid"))

def spectrum(s):
    k=[k for k in keys if k[0]<=s<k[1]]; fs=reg[k[0]]; lo,hi=0,len(fs)-1
    while lo<=hi:
        m=(lo+hi)//2; o=ft(*fs[m])
        if s<o[0]["lo"]: hi=m-1
        elif s>o[-1]["hi"]: lo=m+1
        else:
            for g in o:
                if g["lo"]<=s<=g["hi"]:
                    i=np.where(ids_of(fs[m][0],g)==s)[0]; return flux_of(fs[m][0],g,int(i[0])) if len(i) else None
            return None
class RT:
    def __init__(s,t): s.sp=[CubicSpline(W,rot(t,v)) for v in VS]
    def at(s,k,v): return s.sp[k](W/(1+v/C))
def shifts(f,tref):
    y=np.interp(W,W[np.isfinite(f)],f[np.isfinite(f)])/np.nanmedian(f); e=np.ones(961); tref=np.clip(tref,TS[0],TS[-1])
    b=min(((fitv(TT[t],y,e,MASK["NOCA"])+(t,)) for t in TS if abs(t-tref)<=400),key=lambda r:r[3])
    return {m:fitv(TT[b[4]],y,e,MASK[m],kfix=b[2])[:2] for m in("ALL","NOCORE","NOCA")}
if __name__=="__main__":
    D=pathlib.Path(__file__).resolve().parent; q=list(csv.DictReader(open(D/"templates.csv"))); TS=[int(k[1:]) for k in q[0] if k[0]=="T"]; TT={t:RT(np.array([float(r["T%d"%t]) for r in q])) for t in TS}
    ROWS=list(csv.DictReader(open(D/"stars.csv"))); a=sys.argv[1] if len(sys.argv)>1 else "10"
    if a!="all": ROWS=[ROWS[i] for i in np.random.default_rng(int(sys.argv[2]) if len(sys.argv)>2 else 1).choice(len(ROWS),int(a),replace=False)]
    out=[]; keep={}
    for r in ROWS:
        f=spectrum(int(r["source_id"]))
        if f is None: print(r["source_id"],"no spectrum"); continue
        keep[r["source_id"]]=f.astype("f4"); v=shifts(f,float(r["teff_survey"] or r["teff_template"])); n=[v["ALL"][0],v["NOCORE"][0],v["NOCA"][0]]; out.append([r["source_id"]]+["%.3f"%x for x in n])
        print(r["source_id"],r["group"],"full %+.3f (table %s)  cores cut %+.3f (%s)  calcium cut %+.3f (%s)"%(n[0],r["shift_full"],n[1],r["shift_core_cut"],n[2],r["shift_ca_cut"]),flush=True)
    if a=="all": np.savez_compressed("spectra.npz",ids=np.array(list(keep)),flux=np.array(list(keep.values()))); w=csv.writer(open("remeasured.csv","w",newline="")); w.writerow(["source_id","shift_full","shift_core_cut","shift_ca_cut"]); w.writerows(out)
