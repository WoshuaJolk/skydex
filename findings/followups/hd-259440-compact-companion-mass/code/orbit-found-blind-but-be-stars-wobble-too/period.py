"""Period and time of the orbit from the Gaia passes alone, against 317.3 days and the speeds"""
from hd import *
from multiprocessing import Pool
def g(a):
    own,P,e,x=a;d=ld(I,own);return -like(d,cols(d,P,e,x))[1][0]
def job(own):
    d=ld(I,own);out=[];b0=like(d,cols(d,300,0,J))[0]
    P=np.arange(280,361,2.5);c=np.array([[max(-like(d,cols(d,p,e,J+f*p))[1][0] for f in(np.arange(0,1,.05) if e else [0])) for e in(0,.2,.4,.6)] for p in P]).max(1)+b0
    ok=P[c>c.max()-1];ok2=P[c>c.max()-4];out.append('period %.0f (1 error %.0f to %.0f, 2 errors %.0f to %.0f), gain %.1f'%(P[c.argmax()],ok.min(),ok.max(),ok2.min(),ok2.max(),c.max()))
    for e in(.4,.75):
        T=np.arange(0,1,.02);c=np.array([-like(d,cols(d,317.3,e,2454857.5+f*317.3))[1][0]+b0 for f in T]);k=c>c.max()-1;out.append('e %.2f: best phase of closest approach %.2f gain %.1f; within 1: %s; within 4: %s'%(e,T[c.argmax()],c.max(),np.round(T[k],2),np.round(T[c>c.max()-4],2)))
    return own,out
if __name__=='__main__':
    with Pool(2) as p:
        for o,x in p.map(job,(False,True)):print('strict' if o else 'Gaia CCDs','\n   '.join(['']+x))
    print('speeds (phase 0 = JD 2454857.5): SALT+C12 .417+-.030 e .40, SALT+M18 .582+-.013 e .75, C12 .990 e .83, M18 .575 e .76')
