# is there a cycle of the star with the period of the slow signal, and could it make the slow speeds?
import json,numpy as np, col as K
R=json.load(open('rvs.json')); A=json.load(open('act.json')); t,v,e,st=K.night(*K.S['ours']); j=K.jit(t,v,e,st); s=np.hypot(e,j[st]); at=np.array([a['bjd'] for a in A]); T=t-2457500; O=np.array([[a==k for k in range(3)] for a in st],float); h=np.random.default_rng(1)
sn=lambda P:[np.cos(2*np.pi*T/P),np.sin(2*np.pi*T/P)]
def ls(M,y,w):
    q=np.sqrt(w); M=np.column_stack(M); V=np.linalg.inv((M*w[:,None]).T@M); c=V@(M.T@(w*y)); r=y-M@c; return c,V,r
for n in('S','Ha','Ha16'):
    x=np.array([a[n] for a in A]); x=np.array([np.mean(x[np.floor(at)==np.floor(a)]) for a in t]); r=x.copy()
    for k in range(3): r[st==k]-=np.median(r[st==k])
    sc=1.4826*np.median(abs(r)); r=np.clip(r/sc,-4,4); 
    for nm,k in(('all',st>=0),('2015-2025',st==2)):
        OO=O[k][:,O[k].any(0)]; c,V,z=ls([OO,*[a[k] for a in sn(4230.)]],r[k],np.ones(k.sum())); V=V*z.var(); amp=np.hypot(*c[-2:]); er=V[-1,-1]**.5
        # speed change per unit of activity, measured inside seasons only (slow signal and 83 days taken out)
        sea=np.floor(2000.3+(t[k]-2451544.5)/365.25); D=np.array([[a==b for b in np.unique(sea)] for a in sea],float); c2,V2,z2=ls([D,r[k][:,None],*[a[k] for a in sn(83.182)]],v[k],1/s[k]**2); i=D.shape[1]; sl,es=c2[i],V2[i,i]**.5
        # share of the slow speed signal left when activity is fitted too
        c3,V3,_=ls([OO,r[k][:,None],*[a[k] for a in sn(83.182)],*[a[k] for a in sn(4230.)]],v[k],1/s[k]**2); c4,V4,_=ls([OO,*[a[k] for a in sn(83.182)],*[a[k] for a in sn(4230.)]],v[k],1/s[k]**2)
        d=np.degrees(np.arctan2(c[-1],c[-2])-np.arctan2(c4[-1],c4[-2])); d=(d+180)%360-180
        print('%-5s %-9s cycle of 4230 d in activity %.2f +- %.2f (units of its scatter), %.0f deg from the speeds; speed per unit inside seasons %.1f +- %.1f m/s, so a cycle gives %.1f m/s (at most %.1f, 95%%) | slow speeds %.1f, with activity fitted too %.1f +- %.1f'%(n,nm,amp,er,d,sl,es,abs(amp*sl),(amp+1.6*er)*(abs(sl)+1.6*es),np.hypot(*c4[-2:]),np.hypot(*c3[-2:]),V3[-1,-1]**.5))
# would the calcium lines have shown a cycle? planted sine in the real scatter
