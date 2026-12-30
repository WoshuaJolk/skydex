# best fit at each fixed mass, period free from 5 to 1000 years. run: mass.py SPEEDS COLOUR UCAC PROCS
import json,sys,glob,numpy as np, g62 as K
from multiprocessing import Pool
from scipy.optimize import least_squares,minimize_scalar
M=[2,3,4,5,6,8,10,13,16,20,25,30,40,55,75,100,130]; EM=(.45,.75,.95)
S=[r[3] for f in sorted(glob.glob('g62_*.json')) for r in json.load(open(f))]
def go(q,m,em,its=5):
    q=np.array(q,float); q[2]-=round(q[2]); lo=[np.log(5),0,-9,-40,-40,-20]; hi=[np.log(1000),em,9,40,40,20]; j=dict(G=.035,H=2.3 if K.SP!='all' else 10.); y=q[:6].copy(); y[1]=min(max(y[1],1e-3),em-1e-3); y[0]=np.clip(y[0],lo[0]+.01,hi[0]-.01); last=1e9; f=lambda z:np.concatenate(K.parts(np.r_[z,np.log(m)],j)[:2])
    for it in range(its):
        y=least_squares(f,y,bounds=(lo,hi),x_scale=[.1,.05,.05,.2,.2,.2],max_nfev=60).x; q=np.r_[y,np.log(m)]
        for n,b in(('G',(.0001,.3)),('H',(.05,40))):
            def h(x): z=dict(j); z[n]=x; return K.m2(q,z)
            j[n]=float(minimize_scalar(h,bounds=b,method='bounded').x)
        c=K.m2(q,j)
        if last-c<.03: break
        last=c
    return float(c),q.tolist(),dict(j)
def job(a):
    m,em,Q=a; b=None
    for q in Q:
        try: r=go(q,m,em)
        except Exception: continue
        if b is None or r[0]<b[0]: b=r
    return m,em,b
def near(m,em):   # starts: published-style orbits of similar mass, spread over tilt and period
    z=sorted(S,key=lambda q:abs(q[6]-np.log(m))+.0*q[0]); seen=set(); o=[]
    for q in z:
        k=(round(np.cos(q[5])*4),round(q[0]*1.5),round(q[1]*3))
        if k in seen: continue
        seen.add(k); o.append(q)
        if len(o)==14: break
    return o
if __name__=='__main__':
    o={}
    with Pool(int(sys.argv[4])) as p:
        for rd in range(3):
            js=[]
            for i,m in enumerate(M):
                for em in EM:
                    if rd==0: Q=near(m,em); js+=[(m,em,Q[:7]),(m,em,Q[7:])]
                    else: js.append((m,em,[o[k][1] for k in o if k[0] in M[max(0,i-1):i+2] and o[k]]))
            for m,em,b in p.imap_unordered(job,js,chunksize=1):
                if b and ((m,em) not in o or b[0]<o[m,em][0]): o[m,em]=b
    b0={em:min(o[m,em][0] for m in M) for em in EM}; print(*sys.argv[1:4],'best',{k:round(v,2) for k,v in b0.items()})
    for m in M: print('%4d MJ '%m,' | '.join('%5.1f P%5.0f e%.2f i%4.0f'%(o[m,em][0]-b0[em],np.exp(o[m,em][1][0]),o[m,em][1][1],np.degrees(np.arccos(np.cos(o[m,em][1][5])))) for em in EM))
    json.dump([[m,em,*o[m,em]] for m,em in o],open('mass_%s_%s_%s.json'%tuple(sys.argv[1:4]),'w'),default=float)
