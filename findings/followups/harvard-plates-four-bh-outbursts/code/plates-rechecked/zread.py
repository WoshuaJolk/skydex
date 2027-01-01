import struct
def index(path):
    """Read stored entries from the local headers, so it works while another process is appending."""
    out={}; f=open(path,'rb')
    while True:
        h=f.read(30)
        if len(h)<30 or h[:4]!=b'PK\x03\x04': break
        _,_,_,_,_,_,_,cs,us,nl,el=struct.unpack('<4s5H3I2H',h); nm=f.read(nl).decode(); f.seek(el,1); out[nm]=(f.tell(),cs); f.seek(cs,1)
    f.seek(0,2); n=f.tell(); return {k:v for k,v in out.items() if v[0]+v[1]<=n}
def read(path,pos):
    f=open(path,'rb'); f.seek(pos[0]); return f.read(pos[1])
