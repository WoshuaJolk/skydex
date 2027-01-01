"""The one read of the 2007 images. Refuses to start unless STAMP.txt (main's stamp) holds the sha256 of RULE.md and of every program used."""
import hashlib,os,sys,json,numpy as np
H=os.path.dirname(os.path.abspath(__file__)); TEST=sys.argv[2] if sys.argv[1:2]==["--test"] else None   # test = simulated files in another folder
DIR=os.path.realpath(TEST or H+"/dati"); OUT=(TEST or H)+"/result2007"; assert not (TEST and DIR==os.path.realpath(H+"/dati"))
st=open(H+"/STAMP.txt").read() if os.path.exists(H+"/STAMP.txt") else ""
for f in("RULE.md","psf.py","search.py","geom.py","run2007.py","sim.py","centres.tsv","thr.txt","ghost.npz"):
    if hashlib.sha256(open(H+"/"+f,"rb").read()).hexdigest() not in st and not TEST: sys.exit("NOT STAMPED: "+f)
from astropy.io import fits
import search as S
from geom import sample, orbits
n=S.n; fr=[];mk=[];filt=[];vis=[];CD=[];nm=[]
for l in open(H+"/centres.tsv"):                                   # integer centres published by Li, Mohammad & Salunkhe (Skydex exposures.csv)
    i,x,y=l.split(); x,y=int(x),int(y)
    with fits.open(DIR+"/%s_c0m.fits"%i) as h, fits.open(DIR+"/%s_c1m.fits"%i) as q:
        s=h[1].header; d=h[1].data.astype(float)*7.12; dq=q[1].data; assert s.get("DETECTOR",1)==1
        t=(slice(y-n//2,y+n//2+1),slice(x-n//2,x+n//2+1)); fr.append(d[t]); mk.append((dq[t]==0)&np.isfinite(d[t])); filt.append(h[0].header["FILTNAM1"].strip()); vis.append(int(i[4:6])); CD.append(3600*np.array([[s["CD1_1"],s["CD1_2"]],[s["CD2_1"],s["CD2_2"]]])); nm.append(i)
fr=np.array(fr); rr=np.hypot(S.xx,S.yy); bg=np.median(fr[:,rr>12]); var0=max(bg,0)+1.5+5.3**2
dt=S.Data(fr,var0,np.array(mk),filt,vis,CD); MA,MD=dt.maps(); rng=np.random.default_rng(20270101)                    # door thresholds from thr.txt, fixed before opening
TA,TB=(float(x) for x in open(H+"/thr.txt").read().split()); GH=S.ghost_maps([dt.CD[np.where(dt.vis==v)[0][0]] for v in np.unique(dt.vis)],H+"/ghost.npz")
orb=orbits(2000000,rng); r=S.both(MA,MD,orb,GH); word,b=S.verdict(r,TA,TB)
S_,L,z=S.stat(MA,MD,orb,True); D_=S.lookup(MD,orb[:,b:b+1])[:,0]; ratio=float((z[:,b]*np.sqrt(D_)).sum()/max(D_.sum(),1e-9)); BL=S.blank(MA,orb[:,b]) if word!="nothing" else MA; NN=120 if TEST else 3000
def part(k): return S.nullboth(BL,MD,orb[:,:1000000],NN//6,np.random.default_rng([2027,k]),None)
import multiprocessing as mp
with mp.get_context("fork").Pool(6) as P: nul=np.array(sum(P.map(part,range(6)),[]),float)
fa=((nul[:,0]>TA)&(nul[:,1]>=3))|(nul[:,2]>TB)                      # false alarms of both doors in these very images, candidate emptied
res=dict(verdict=word,doors=r,thresholds=[TA,TB],ratio=ratio,mag=float(-2.5*np.log10(max(ratio,1e-6))),best_offsets=orb[:,b].tolist(),best_SN=z[:,b].tolist(),peaks=S.peaks(MA,MD)[:12],peaks_ghost_removed=S.peaks(MA,MD,ghost=GH)[:12],
 false_alarms=int(fa.sum()),rotations=len(nul),p_sum=float((1+(nul[:,0]>=S_).sum())/(1+len(nul))),p_single=float((1+(nul[:,2]>=(r["B"] or [0])[0]).sum())/(1+len(nul))),reversed_sum=float(S.stat(MA,MD,orb[::-1])),chi2=[float(x) for x in dt.chi],ring=[float(x) for x in dt.scale[1]],
 sigma=[[float(np.median(1/np.sqrt(MD[v][np.abs(S.RR-q)<.02]))) for q in(.16,.22,.4)] for v in range(5)])
# power in these very images: planted moons, candidate emptied first
import sim
pool=sample(6000,rng)[3][:5]; pl=[]; base=np.array([ -max(ratio,0)*dt.moon(f,*orb[list(np.unique(dt.vis)).index(dt.vis[f]),b]) for f in range(len(dt.fr))]) if word!="nothing" else 0
vi=np.array([list(np.unique(dt.vis)).index(v) for v in dt.vis]); keep=dt.vis; 
for k in range(8 if TEST else 100):
    o=pool[:,k]
    for mag in(5.,5.6):
        dt.vis=vi; x=sim.plant(dt,o,10**(-.4*mag),rng)+base; A,D=dt.maps(x); dt.vis=keep; q=S.both(A,D,orb[:,:1000000],GH); w,i=S.verdict(q,TA,TB); pl.append([mag,w=="recovered" and (np.hypot(*(orb[:,i]-o).T)<.06).sum()>=2,w!="nothing"])
for mag in(5.,5.6): res["power_%.1f"%mag]=float(np.mean([x[1] for x in pl if x[0]==mag]))
json.dump(res,open(OUT+".json","w"),indent=1,default=float); np.savez(OUT+".npz",MA=MA,MD=MD,res=dt.res,sig=dt.sig,mask=dt.mask,nul=nul,names=nm,GH=GH); print(json.dumps(res,indent=1,default=float))

# picture of the five visits after subtraction
import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
from scipy.ndimage import map_coordinates, gaussian_filter
c=dt.clean(); g=np.linspace(.5,-.5,201); h=-g; E,N=np.meshgrid(g,h); V=np.unique(dt.vis); day=["21 Oct","27 Oct","31 Oct","5 Nov","10 Nov"]; fig,ax=plt.subplots(1,5,figsize=(17,4.5),facecolor="white")
for k,v in enumerate(V):
    im=[]
    for f in np.where(dt.vis==v)[0]:
        iv=np.linalg.inv(dt.CD[f]); x=iv[0,0]*E+iv[0,1]*N+dt.pos[f,0]+(n-1)/2; y=iv[1,0]*E+iv[1,1]*N+dt.pos[f,1]+(n-1)/2
        im.append(map_coordinates(np.where(dt.mask[f],c[f],0)/dt.flux[f],[y,x],order=1)/(.27 if dt.filt[f]=="F606W" else .19))
    a=np.sort(np.array(im),0)[1:3].mean(0); a=gaussian_filter(a,4); q=np.hypot(E,N); ax[k].imshow(np.where(q<.1,0,a),extent=[.5,-.5,-.5,.5],origin="lower",cmap="gray",vmin=-.004,vmax=.006)
    ax[k].add_patch(plt.Circle((0,0),.1,fc="0.35",ec="0.6")); ax[k].set_title(day[k]+" 2007",fontsize=12); ax[k].set_xticks([]); ax[k].set_yticks([])
    if word!="nothing": ax[k].add_patch(plt.Circle(orb[k,b],.06,fill=False,ec="#ffd24a",lw=1.8,ls="-" if z[k,b]>=2 else ":"))
ax[0].plot([.45,.25],[-.45,-.45],color="white",lw=2.5); ax[0].text(.35,-.43,'0.2"',color="white",ha="center")
for d_,l in(((0,1),"N"),((1,0),"E")): ax[0].annotate("",(-.42+.13*d_[0],-.43+.13*d_[1]),(-.42,-.43),arrowprops=dict(arrowstyle="->",color="white")); ax[0].text(-.42+.16*d_[0],-.43+.16*d_[1],l,color="white",ha="center",va="center")
fig.text(.5,.03,("SIMULATED IMAGES, TEST. " if TEST else "")+"Achlys, Hubble WFPC2, Achlys' own light removed (grey disc: hidden centre). "+{"nothing":"No moon found.","seen once":"Circles: the orbit of the candidate seen in one visit only, not confirmed (dotted: not seen there).","recovered":"Circles: the best orbit (dotted: not seen in that visit)."}[word]+"\nImages: NASA/ESA Hubble Space Telescope, programme 11169 (PI M. E. Brown). Moon discovered by M. E. Brown and T.-A. Suer. Processing: this work.",ha="center",fontsize=9)
plt.subplots_adjust(left=.01,right=.99,top=.92,bottom=.14,wspace=.03); plt.savefig(OUT+".png",dpi=130)
