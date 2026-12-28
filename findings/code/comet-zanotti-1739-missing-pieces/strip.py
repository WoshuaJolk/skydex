from zan import *; import orb
def paths():
    out={}
    for nm in ('W1_0','W1_1','X2_0','X2_1','X2_2'):
        f=orb.load('fit_'+nm); E0=float(f['E0']); 
        t=E0-300
        while True:
            b0=back(f['s'],E0,t)
            if np.linalg.norm(b0[:3])>40*AU: break
            t-=1000
        out[nm]=(bel(b0,t),np.linalg.norm(b0[:3]))
    return out
def pos(b,R,tps,t):   # apparent sky place at time t for pieces with perihelion near tps (gravity only)
    S,T=start(b,np.full(len(tps),b['ia']),tps,None,R); X_=np.array([goto(S[k],T[k],np.zeros(3),t)[0] if T[k]<t else np.full(6,np.nan) for k in range(len(tps))]); return X_
def sky(X_,t):
    e=body(5,t)[:3]; s_=sun(t)[:3]; d=X_[:,:3]-e; D=np.linalg.norm(d,axis=1); d=d-X_[:,3:]*(D/(299792.458*86400))[:,None]; D=np.linalg.norm(d,axis=1); r=np.linalg.norm(X_[:,:3]-s_,axis=1); R=np.linalg.norm(e-s_); el=np.degrees(np.arccos(np.clip((R*R+D*D-r*r)/(2*R*D),-1,1))); return np.degrees(np.arctan2(d[:,1],d[:,0]))%360,np.degrees(np.arcsin(d[:,2]/D)),r/AU,D/AU,el
if __name__=='__main__':
    P=paths()
    for k,(b,R) in P.items(): print(k,'bary q %.4f 1/a %.6f'%(b['q']/AU,b['ia']*AU),'P=(%.4f %.4f %.4f)'%tuple(b['P']),'peri',cal(b['tp']))
    t=jd(2026,12,28); off=np.array([-1500,-700,-365,-180,-120,-90,-60,-30,0,20,40,60,90,120,180,270,365,550,730,1100,1800,2900.]); tps=jd(2026,12,28)+off
    res={k:sky(pos(P[k][0],P[k][1],tps,t),t) for k in P}
    print('piece arrives | r D sun-angle | RA Dec from W1_1 | X2_1 | X2_0 | W1_0 (offsets deg from X2_1)')
    a0,d0,r,D,el=res['X2_1']
    for i in range(len(tps)):
        c=np.cos(np.radians(d0[i])); print(cal(tps[i])[:10],'r %.2f D %.2f sun %3.0f | %.2f %+.2f |'%(r[i],D[i],el[i],a0[i],d0[i]),' '.join('%s %+.2f %+.2f'%(k,((res[k][0][i]-a0[i]+180)%360-180)*c,res[k][1][i]-d0[i]) for k in ('W1_1','X2_0','W1_0','X2_2')))
    print('the two known pieces, before discovery')
    for nm,E in (('W1_1',0),('X2_1',0)):
        b,R=P[nm]
        for d in ((2025,12,1),(2026,2,1),(2026,4,1),(2026,6,1),(2026,7,15),(2026,8,15),(2026,9,15),(2026,10,1),(2026,10,15),(2026,11,1),(2026,11,15),(2026,12,1)):
            t=jd(*d); x=sky(pos(b,R,np.array([b['tp']]),t),t); print(nm,'%d-%02d-%02d'%d,'RA %.2f Dec %+.2f r %.2f D %.2f sun %.0f'%tuple(v[0] for v in x))
