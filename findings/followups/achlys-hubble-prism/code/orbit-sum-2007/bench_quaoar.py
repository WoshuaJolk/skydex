"""Real WFPC2 check without touching Achlys 2007: three Quaoar visits (cutouts published by Li, Mohammad & Salunkhe). Same code must show Weywot and gives the real noise of the subtraction."""
import numpy as np, psf, search as S, sys
n=S.n
for f,v in S.LAM.items(): S.CAMS[f]=psf.Cam(.0455,*v,n,disc=.018)
ex=[l.strip().split(",") for l in open("quaoar/exp.csv")]; px={}
for l in open("quaoar/pix.csv"):
    a=l.strip().split(","); px.setdefault(a[0],{})[int(float(a[1]))]=np.array(a[2:],float)
fr=[];CD=[]
for e in ex:
    w=np.array([px[e[0]][k] for k in sorted(px[e[0]])]); assert w.shape==(65,65); c=32; im=w[c-n//2:c+n//2+1,c-n//2:c+n//2+1]*7.12; fr.append(im); CD.append(np.array(e[2:],float).reshape(2,2))
fr=np.array(fr); CD=np.array(CD); print("pixel scale",np.sqrt(abs(np.linalg.det(CD[0])))); bg=np.median(fr[:,np.hypot(S.xx,S.yy)>12]); print("background e",bg)
dt=S.Data(fr,max(bg,0)+1.5+5.3**2,np.isfinite(fr),[e[1] for e in ex],[int(e[0][4:6]) for e in ex],CD); MA,MD=dt.maps()
print("chi2",dt.chi,"flux",dt.flux.round(),"masked",1-dt.mask.mean()); print("ring scale",np.round(dt.scale[1],1)); rr=np.hypot(S.GE,S.GN); pa=np.degrees(np.arctan2(S.GE,S.GN))%360
for r in(.16,.22,.3,.4): m=(abs(rr-r)<.02); print("r",r,"sigma(ratio)/visit",[round(float(np.median(1/np.sqrt(MD[v][m]))),5) for v in range(3)],"scatter of map values",[round(float(1.4826*np.median(np.abs(MA[v][m]-np.median(MA[v][m])))),5) for v in range(3)])
for v in range(3):
    z=MA[v]*np.sqrt(MD[v]); z[(rr<.12)|(rr>.56)]=0; L=(z>=np.roll(z,1,0))&(z>=np.roll(z,-1,0))&(z>=np.roll(z,1,1))&(z>=np.roll(z,-1,1)); I=sorted(zip(*np.where(L)),key=lambda q:-z[q])[:4]; print("visit",v,"peaks S/N sep PA ratio:",[(round(float(z[i]),1),round(float(rr[i]),3),round(float(pa[i])),round(float(MA[v][i]),4)) for i in I])

# Weywot emptied; fixed pattern map; real-frame null for both doors
from geom import sample, orbits
W=[]
for v in range(3): z=np.where((rr>.3)&(rr<.5),MA[v]*np.sqrt(MD[v]),0); i=np.unravel_index(z.argmax(),z.shape); W.append([S.GE[i],S.GN[i]])
A0,D0=dt.maps(pattern=False); G=np.array([np.where(np.hypot(S.GE-W[v][0],S.GN-W[v][1])<.09,np.nan,A0[v]) for v in range(3)]); G=np.nan_to_num(np.nanmedian(G,0)); np.savez("ghost.npz",ghost=G,CD=CD[0])
print("fixed pattern above 0.28 % of the primary: part of the zone .12-.56:",(G[S.ZONE]>.0028).mean(), "at .15-.25:",(G[(rr>.15)&(rr<.25)]>.0028).mean())
# Weywot subtracted from the frames themselves, then the whole chain again
base=np.array([-(MA[v]*(np.hypot(S.GE-W[v][0],S.GN-W[v][1])<.03)).max()*dt.moon(f,*W[v]) for f,v in enumerate(np.searchsorted(np.unique(dt.vis),dt.vis))]); MA,MD=dt.maps(base)
for v in range(3): print("visit",v,"strongest peaks without Weywot (S/N, sep, PA, ratio):",[(round(a,1),round(float(np.hypot(e,nn)),3),round(float(np.degrees(np.arctan2(e,nn))%360)),round(r_,4)) for a,_,e,nn,r_ in S.peaks(MA[v:v+1],MD[v:v+1],lo=2.)[:4]])
q=3.3/2.1 ; MA=MA*q; MD=MD/q**2                                     # noise scaled from Quaoar (0.07 %) to Achlys (0.11 %)
# a control set = the three real visits once each (turned, mirrored) + two visits of a simulated moonless set; no visit is used twice
import sim
out=[]
if len(sys.argv)>1:
    S.CAMS.update({f:psf.Cam(.0455,*v,n) for f,v in S.LAM.items()}); rng=np.random.default_rng(900+int(sys.argv[2])); orb=orbits(1000000,rng)
    for s in range(int(sys.argv[1])//250):
        MS,DS=sim.make(rng).maps()
        for k in range(250):
            two=rng.permutation(5)[:2]; A=np.concatenate([[MA[v][::rng.choice([1,-1])] for v in range(3)],MS[two]]); DD=np.concatenate([MD,DS[two]]); o=rng.permutation(5); out+=S.nullboth(A[o],DD[o],orb,1,rng)
        np.save("null_quaoar_%s.npy"%sys.argv[2],np.array(out))
if out: x=np.array(out); print("Quaoar nulls",len(x),"SA .99/.999/max",np.quantile(x[:,0],[.99,.999,1]),"SB",np.quantile(x[:,2],[.5,.9,.99,.999,1]))
if len(sys.argv)<2:
    print("Weywot places",np.round(W,3).tolist())
    for v in range(3): z=MA[v]*np.sqrt(MD[v]); print("visit",v,"left after emptying:",[(round(a,1),round(float(np.hypot(e,nn)),3),round(float(np.degrees(np.arctan2(e,nn))%360)),round(r_/q,4)) for a,_,e,nn,r_ in S.peaks(MA[v:v+1],MD[v:v+1],lo=2.)[:5]],"distance to Weywot",[round(float(np.hypot(e-W[v][0],nn-W[v][1])),3) for a,_,e,nn,r_ in S.peaks(MA[v:v+1],MD[v:v+1],lo=2.)[:5]])
