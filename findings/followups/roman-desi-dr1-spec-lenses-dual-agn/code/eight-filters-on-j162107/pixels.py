"""Read SCI and DQ strips for the three diagnostic bands (public 1009 L2 ASDF)."""
from fetch import *
import re
import numpy as np
import lz4.block
import pyarrow.parquet as pq

def read(url,i,j=None):
    span=str(i) if j is None else f'{i}-{j}'
    r=http.request('GET',url,headers={'Range':'bytes='+span})
    assert r.status==206 and (j is None or r.headers['Content-Range'].startswith('bytes '+span+'/'))
    return r.data

def strip(url,offset,y,dtype):
    h=read(url,offset,offset+57)
    assert h[:4]==b'\xd3BLK' and int.from_bytes(h[30:38],'big')==4088**2*4
    p=offset+6+int.from_bytes(h[4:6],'big')
    a,b=4088*4*(y-52),4088*4*(y+52)
    assert a>0 and b<=4088**2*4
    if h[10:14]==bytes(4):
        buf=read(url,p+a,p+b-1)
    else:
        assert h[10:14]==b'lz4\0'
        blocks=[]
        unit=4194304
        for k in range((b-1)//unit+1):
            n=int.from_bytes(read(url,p,p+3),'big')
            if k>=a//unit:
                block=lz4.block.decompress(read(url,p+4,p+3+n))
                assert len(block)==min(unit,4088**2*4-k*unit)
                blocks.append(block[max(0,a-k*unit):b-k*unit])
            p+=4+n
        buf=b''.join(blocks)
    return np.frombuffer(buf,dtype).reshape(-1,4088)

def fetch_strip(j):
    n=stem(*j)
    file=Path('strips',n+'.npz')
    if file.exists(): return
    t=pq.read_table('cache/'+n+'_cat.parquet',columns=['ra_psf','dec_psf','y_psf']).to_pandas()
    ix=np.hypot((t.ra_psf-245.279947)*2030,(t.dec_psf-55.687146)*3600).idxmin()
    y=round(t.loc[ix,'y_psf'])
    url=URL+'L2/'+n+'_cal.asdf'
    doc=read(url,0,119999).split(b'\n...\n')[0].decode()
    scale=np.prod([float(re.search(k+r': ([\d.eE+-]+)',doc)[1]) for k in ('conversion_megajanskys','pixel_area')])*1.e15
    idx=re.findall(rb'\n- (\d+)',read(url,-2048).split(b'#ASDF BLOCK INDEX')[-1])
    def plane(name,dtype):
        m=re.search(r'\n  '+name+r': !core/ndarray-\S+\s+source: (\d+)\s+datatype: \w+32\s+byteorder: little\s+shape: \[4088, 4088\]',doc)
        return strip(url,int(idx[int(m[1])]),y,dtype)
    np.savez(file,y0=y-52,scale=scale,data=plane('data','<f4'),dq=plane('dq','<u4'))

if __name__=='__main__':
    Path('strips').mkdir(exist_ok=True)
    js=[j for j in jobs(pair) if j[0] in ('f106','f158','f184')]
    with cf.ThreadPoolExecutor(5) as pool:
        for i,f in enumerate(cf.as_completed([pool.submit(fetch_strip,j) for j in js]),1):
            if f.exception(): print(f.exception(),flush=True)
            if i%10==0: print(i,len(js),flush=True)
