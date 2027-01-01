import csv,numpy as np
from scipy.optimize import least_squares
TC=67.19/86400 # TT vs UTC etc ignored; negligible
def gaia(s,f='rv.csv',clean=True):
    R=[(float(r['obs_time_rv'])+2455197.5,float(r['radial_velocity']),float(r['radial_velocity_error'])) for r in csv.DictReader(open(f)) if r['source_id']==s and r['rv_validity_flag']=='true' and r['radial_velocity'] and not(clean and r['outlier_status'] not in('0',''))]
    return np.array(R).T
def latham(n):
    L=open('lat.tsv',encoding='utf8').read().split('\n'); i=[k for k,l in enumerate(L) if l.startswith('#Table')]
    R=[l.split('\t') for l in L[i[1]:i[2]]]; return np.array([(float(r[3]),float(r[4]),float(r[5])) for r in R if len(r)>5 and r[1].strip()==n]).T
def halb(ag='+02 1472'):
    R=[]
    for l in open('hal.tsv',encoding='utf8').read().split('\n')[340:4128]:
        r=l.split('\t')
        if len(r)>9 and r[4].strip()==ag and r[9].strip()!='R':
            R.append((float(r[5])+2400000,float(r[6]),float(r[7])))
    return np.array(R).T
def curve(t,P,l0,k,h,K,t0,wd=0):
    # k=e cos w, h=e sin w at t0; l0 = mean longitude at t0 (M+w); wd rad/day
    e=min(np.hypot(k,h),.95); w=np.arctan2(h,k)+wd*(t-t0); M=np.mod(l0+2*np.pi*(t-t0)/P-w,2*np.pi); E=M+e*np.sin(M)
    for _ in range(12): E=E-(E-e*np.sin(E)-M)/(1-e*np.cos(E))
    f=2*np.arctan2(np.sqrt(1+e)*np.sin(E/2),np.sqrt(1-e)*np.cos(E/2)); return K*(np.cos(f+w)+e*np.cos(w))
def single(t,v,s,P,fixP=0):
    t0=t.mean(); b=None
    for l in np.arange(0,6.28,.8):
        for w in (0,1.57,3.14,4.7):
            r=least_squares(lambda q:(curve(t,q[0]*P,q[1],q[2],q[3],q[4],t0)+q[5]-v)/s,[1,l,.2*np.cos(w),.2*np.sin(w),(v.max()-v.min())/2,v.mean()],x_scale=[1e-4,.1,.05,.05,1,1],bounds=([1-(fixP or .015),-10,-.9,-.9,.1,-900],[1+(fixP or .015),20,.9,.9,300,900]),max_nfev=80)
            if b is None or r.cost<b.cost: b=r
    q=b.x; C=np.linalg.pinv(b.jac.T@b.jac); red=2*b.cost/(len(t)-6); e=np.hypot(q[2],q[3]); J=np.array([-q[3],q[2]])/e**2; ew=np.sqrt(J@C[2:4,2:4]@J*max(red,1))
    return dict(P=q[0]*P,eP=np.sqrt(C[0,0]*max(red,1))*P,e=e,w=np.degrees(np.arctan2(q[3],q[2]))%360,ew=np.degrees(ew),K=q[4],g=q[5],red=red,l=q[1],t0=t0,n=len(t),q=q,rms=np.sqrt(np.mean((b.fun*s)**2)))
def joint(D,P,turn=True,shape=False,x0=None,wds=None,Ps=None):
    t=np.concatenate([d[0] for d in D]); v=np.concatenate([d[1] for d in D]); s=np.concatenate([d[2] for d in D]); G=np.concatenate([np.full(len(d[0]),i) for i,d in enumerate(D)]); t0=2453500.; n=len(D)
    def mod(q):
        c=curve(t,q[0]*P,q[1],q[2],q[3],q[4],t0,q[5]/36525 if turn else 0); o=q[6:6+n][G]
        if shape: z=c/20; o=o+q[6+n:6+2*n][G]*z**2+q[6+2*n:6+3*n][G]*z**3
        return c+o
    b=None; m=6+n+(2*n if shape else 0)
    starts=[x0] if x0 is not None else [[p,l,.2*np.cos(w),.2*np.sin(w),20,wd]+[d[1].mean() for d in D]+[0]*(m-6-n) for p in (Ps if Ps is not None else [1]) for l in np.arange(0,6.28,1.05) for w in (0,2.1,4.2) for wd in ((wds or (-4,0,4)) if turn else (0,))]
    for x in starts:
        r=least_squares(lambda q:(mod(q)-v)/s,x,x_scale=[1e-4,.1,.05,.05,1,1]+[1]*n+[.3]*(m-6-n),max_nfev=60)
        if b is None or r.cost<b.cost: b=r
    C=np.linalg.pinv(b.jac.T@b.jac); q=b.x; return dict(chi=2*b.cost,P=q[0]*P,e=np.hypot(q[2],q[3]),w=np.degrees(np.arctan2(q[3],q[2]))%360,K=q[4],wd=np.degrees(q[5]),ewd=np.degrees(np.sqrt(C[5,5])),q=q,n=len(t),res=b.fun,t=t,G=G)
