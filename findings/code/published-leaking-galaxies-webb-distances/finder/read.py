"""Reads the finished spectrum out of a (cut) file of the DAWN archive: wavelength [micrometers], flux and error [microjansky]"""
import re,struct,numpy as np
def spec(fn):
    b=open(fn,'rb').read(); p=0; k=0
    while True:
        q=p; H={}
        while True:
            c=b[q:q+2880]; q+=2880
            if len(c)<2880: raise ValueError('cut too early '+fn)
            for i in range(0,2880,80):
                l=c[i:i+80].decode('ascii','replace')
                if l[8:10]=='= ': H.setdefault(l[:8].strip(),l[10:].split(' /')[0].strip().strip("'").strip())
            if any(c[i:i+80].startswith(b'END'+b' '*77) for i in range(0,2880,80)): break
        if H.get('XTENSION')=='BINTABLE' and H.get('EXTNAME','SPEC1D')=='SPEC1D': break
        n=0 if int(H.get('NAXIS','0'))==0 else abs(int(H['BITPIX']))//8*int(np.prod([int(H['NAXIS%d'%j]) for j in range(1,int(H['NAXIS'])+1)]))
        p=q+(n+2879)//2880*2880
    nb,nr=int(H['NAXIS1']),int(H['NAXIS2']); nf=int(H['TFIELDS']); names=[H['TTYPE%d'%j] for j in range(1,nf+1)]
    assert all(H['TFORM%d'%j] in('D','1D') for j in range(1,nf+1)),fn
    d=b[q:q+nb*nr]; 
    if len(d)<nb*nr: raise ValueError('table cut '+fn)
    a=np.frombuffer(d,'>f8').reshape(nr,nf).astype(float); w,f,e=(a[:,names.index(x)] for x in('wave','flux','err'))
    ok=np.isfinite(f)&np.isfinite(e)&(e>0); return w,np.where(ok,f,0),np.where(ok,e,np.inf),H
