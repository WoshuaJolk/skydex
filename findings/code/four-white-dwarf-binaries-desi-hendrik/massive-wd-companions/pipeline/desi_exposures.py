import numpy as np,requests,zlib,io,sys,pickle
from astropy.io import fits
n,ra,de,u=sys.argv[1],float(sys.argv[2]),float(sys.argv[3]),sys.argv[4]
r=requests.get(u,stream=True,timeout=120);it=r.iter_content(4<<20);z=zlib.decompressobj(31);buf=bytearray()
def fill():
    global z
    c=next(it)
    while c:
        buf.extend(z.decompress(c));c=z.unused_data
        if c:z=zlib.decompressobj(31)
def rd(k):
    while len(buf)<k:fill()
    o=bytes(buf[:k]);del buf[:k];return o
def skip(k):
    while k>0:
        if not buf:fill()
        m=min(k,len(buf));del buf[:m];k-=m
O={};W=None
try:
    while True:
        h=b''
        while True:
            h+=rd(2880)
            if b'END'+b' '*77 in h[-2880:]:break
        H=fits.Header.fromstring(h.decode('latin1'));na=H['NAXIS'];sz=abs(H['BITPIX'])//8*int(np.prod([H[f'NAXIS{i+1}'] for i in range(na)])) if na else 0;sz+=H.get('PCOUNT',0);pad=-sz%2880;e=H.get('EXTNAME','')
        if e=='FIBERMAP':
            d=rd(sz+pad);T=fits.open(io.BytesIO(fits.PrimaryHDU().header.tostring().encode()+h+d))[1].data
            W=np.where(np.hypot((T['TARGET_RA']-ra)*np.cos(np.radians(de)),T['TARGET_DEC']-de)*3600<1.5)[0];O['fm']=[(int(T['EXPID'][i]),int(T['NIGHT'][i]),float(T['MJD'][i]),float(T['EXPTIME'][i]),int(T['FIBERSTATUS'][i])) for i in W];print(n,u[-40:],len(W),flush=True)
            if not len(W):break
        elif e.endswith('_WAVELENGTH'):O[e]=np.frombuffer(rd(sz),H['BITPIX']==-64 and '>f8' or '>f4').astype(float);skip(pad)
        elif e in('B_FLUX','B_IVAR','R_FLUX','R_IVAR','Z_FLUX','Z_IVAR'):
            nx=H['NAXIS1'];b=abs(H['BITPIX'])//8;L=nx*b;p=0;o=[]
            for i in W:skip(i*L-p);o.append(np.frombuffer(rd(L),'>f4' if b==4 else '>f8').astype(float));p=(i+1)*L
            skip(sz-p+pad);O[e]=np.array(o)
            if e=='Z_IVAR':break
        else:skip(sz+pad)
except StopIteration:pass
pickle.dump(O,open(f"{n}_{u.split('/')[-1][:20]}.pkl",'wb'));print('ok',n,O.get('fm'))
