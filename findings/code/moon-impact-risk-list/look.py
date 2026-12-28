from sky import *
o=Obj(load()['2008 JL3']); jl=np.load('jl3_paths.npz'); M,E=jl['SM'].copy(),jl['SE'].copy(); tp=o.t0; hms=lambda a:'%02dh%02dm%04.1fs'%(int(a/15),int(a*4%60),a*240%60); dms=lambda d:"%+03d %02d %02d"%(int(d),int(abs(d)*60%60),round(abs(d)*3600%60-.5)); out=[]
rate=None
for t in [jd(2026,12,29),jd(2027,1,3),jd(2027,1,8),jd(2027,1,13),jd(2027,1,18),jd(2027,1,28),jd(2027,2,7),jd(2027,3,1),jd(2027,3,10)]:
    M=goto(M,tp,np.zeros((len(M),3)),t); E=goto(E,tp,np.zeros((len(E),3)),t); tp=t; a,d,V,el,D=eph(o,M,np.zeros((len(M),3)),t); b,e,_,_,_=eph(o,E,np.zeros((len(E),3)),t); M2=goto(M[:1],t,np.zeros((1,3)),t+.25); x=eph(o,M2,np.zeros((1,3)),t+.25); c=np.cos(np.radians(d[0])); r=np.hypot((x[0][0]-a[0])*c,x[1][0]-d[0])*3600/6
    s=np.hypot((np.median(a)-np.median(b))*c,np.median(d)-np.median(e))*60; ln=lambda p,q:np.hypot(np.ptp(p)*c,np.ptp(q))*3600
    print(cal(t)[:10],'V %.1f sun %d | Moon strip %s %s (%.0f" long) | Earth strip %s %s (%.0f") | %.0f arcmin apart | moves %.0f"/h'%(np.median(V),np.median(el),hms(np.median(a)),dms(np.median(d)),ln(a,d),hms(np.median(b)),dms(np.median(e)),ln(b,e),s,r)); out.append((cal(t)[:10],np.median(V),np.median(a),np.median(d),ln(a,d),np.median(b),np.median(e),ln(b,e),s))
# sunlight push (Yarkovsky) test: refit is not possible, so shift A2 and look for the strike line again
q0=None
for A2 in (0,1e-12,-1e-12,5e-12,-5e-12):
    o=Obj(load()['2008 JL3']); o.A=np.array([0,A2,0.]); x=deep_res=None
    from deep import deep
    x=deep(o,[2461526.3])[0]; X=o.x0+o.B@(x['best']['c']*np.r_[1,np.zeros(o.B.shape[1]-1)]) if x['best'] else None
    print('A2 %+.0e: P %.2e +- %.0e, c %.4f'%(A2,x['P'],x['err'],x['best']['c'] if x['best'] else 9))
