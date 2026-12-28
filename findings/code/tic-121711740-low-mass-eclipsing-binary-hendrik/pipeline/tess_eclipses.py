import requests,re,io,sys,numpy as np,warnings;warnings.filterwarnings('ignore')
from astropy.io import fits;from astropy.wcs import WCS;from concurrent.futures import ThreadPoolExecutor as TP
B='https://stpubdata.s3.amazonaws.com/';s=int(sys.argv[1]);day=sys.argv[2];ra,de=73.117296,-19.914103;P,TA,TB=44.991,4309.528,4322.767
S=requests.Session()
def rg(u,a,n):
    for _ in range(6):
        try:
            r=S.get(u,headers={'Range':f'bytes={a}-{a+n-1}'},timeout=60)
            if r.status_code==206:return r.content
        except Exception:pass
def ffi(cc):
    c,d=cc;x=S.get(B+f'?list-type=2&prefix=tess/public/ffi/s{s:04d}/{day}/{c}-{d}/&max-keys=3',timeout=60).text;k=re.findall(r'<Key>([^<]*ffic.fits)</Key>',x)
    if not k:return
    b=rg(B+k[0],0,2880*30);i=b.find(b'XTENSION');h=b[i:];e=re.search(rb'END {77}',h).start()+80;H=fits.Header.fromstring(h[:e].decode('latin1'));w=WCS(H);x,y=w.wcs_world2pix(ra,de,0)
    if not(-300<x<2436 and -300<y<2348):return
    try:x,y=w.all_world2pix(ra,de,0)
    except Exception:return
    if 44<x<2092 and 0<y<2048:return c,d,float(x),float(y),k[0]
R=[r for r in TP(8).map(ffi,[(c,d) for c in range(1,5) for d in range(1,5)]) if r];print(R)
c,d,x,y,_=R[0];u=B+f'tess/public/mast/tess-s{s:04d}-{c}-{d}-cube.fits'
b=rg(u,0,2880*20);h0=fits.Header.fromstring(b[:re.search(rb'END {77}',b).start()+80].decode('latin1'));p=(re.search(rb'END {77}',b).start()+80+2879)//2880*2880
i=b.find(b'XTENSION',p);e=re.search(rb'END {77}',b[i:]).start()+80;h=fits.Header.fromstring(b[i:i+e].decode('latin1'));off=i+(e+2879)//2880*2880
N=[h[f'NAXIS{k}'] for k in(1,2,3,4)];print(N,h['BITPIX']);n=N[1];nx,ny=N[2],N[3]
tb=off+(N[0]*n*nx*ny*4+2879)//2880*2880;T=fits.BinTableHDU.from_columns
hb=rg(u,tb,2880*200);e=re.search(rb'END {77}',hb).start()+80;ht=fits.Header.fromstring(hb[:e].decode('latin1'));ds=tb+(e+2879)//2880*2880;raw=rg(u,ds,ht['NAXIS1']*ht['NAXIS2'])
hd=(hb[:(e+2879)//2880*2880])+raw;hd+=b'\0'*(-len(hd)%2880);prim=fits.PrimaryHDU();o=io.BytesIO();prim.writeto(o);tab=fits.open(io.BytesIO(o.getvalue()+hd))[1].data
t=(tab['TSTART']+tab['TSTOP'])/2;q=tab['DQUALITY']==0
xi,yi=int(round(x))-6,int(round(y))-6
def row(r):return np.frombuffer(rg(u,off+((yi+r)*nx+xi)*n*8,13*n*8),'>f4').reshape(13,n,2)[:,:,0]
C=np.stack(list(TP(8).map(row,range(13)))).transpose(2,0,1).astype(float);yy,xx=np.mgrid[:13,:13];rr=np.hypot(xx-(x-xi),yy-(y-yi))
ref=np.nanmedian(C[q],0);o=(rr>4)&(ref<np.percentile(ref[rr>4],40));bg=np.median(C[:,o],1);f=(C*(rr<1.6)).sum((1,2))-bg*(rr<1.6).sum()
np.savez(f's{s}.npz',t=t,q=q,f=f,C=C,rr=rr,bg=bg)
for nm,T0 in(('A',TA),('B',TB)):
    for k in range(-9,3):
        z=T0+k*P;w=q&np.isfinite(f)&(abs(t-z)<.5)
        if w.sum()<30:continue
        inn=w&(abs(t-z)<.03);out=w&(abs(t-z)>.07);pf=np.polyfit(t[out]-z,f[out],1);g=f/np.polyval(pf,t-z);sg=np.std(g[out])
        dep=1-np.mean(g[inn]);print(f'Sektor {s} {nm} BTJD {z:.2f}: Tiefe {dep*100:.1f}+-{sg/max(inn.sum(),1)**.5*100:.1f} % ({inn.sum()} Bilder)')
        D=np.median(C[out],0)-np.median(C[inn],0)-(np.median(bg[out])-np.median(bg[inn]));m=rr<3;print('   Lichtverlust-Schwerpunkt minus Stern (Pixel):',round((D*xx)[m].sum()/D[m].sum()-(x-xi),2),round((D*yy)[m].sum()/D[m].sum()-(y-yi),2))
        j=np.argsort(t);bi=np.arange(-.15,.151,.02);print('   ',[round(float(np.mean(g[w&(t-z>=a)&(t-z<a+.02)])),2) for a in bi if (w&(t-z>=a)&(t-z<a+.02)).any()])
