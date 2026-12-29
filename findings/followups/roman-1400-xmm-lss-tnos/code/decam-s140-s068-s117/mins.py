import numpy as np
def info_min(K,Q,ch,meta,s,buf,PX,f=.5):
    w=np.exp(-.5*ch); rng=np.random.default_rng(1); S=[]
    for k in rng.choice(len(Q),300,p=w/w.sum()):
        P=(K.poly(Q[k])@K.K)[0]; I=0.
        for m,(j,lx,ly,nx,ny,st) in enumerate(meta):
            a=int(round(P[2*j]/PX))-lx;b=int(round(P[2*j+1]/PX))-ly
            if 0<=a<nx and 0<=b<ny and buf[st+b*nx+a]!=0: I+=s[m]**2
        S.append(I)
    print('cutoff: half of median info; fraction of allowed orbits below it',np.mean(np.array(S)<f*np.median(S)).round(3)); return f*np.median(S)
