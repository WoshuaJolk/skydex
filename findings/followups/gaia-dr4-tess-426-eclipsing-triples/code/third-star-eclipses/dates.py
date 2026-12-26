"""Line-up dates from Gaia DR4 orbits (full error matrix), compared with the extra dips; outer period and next dates."""
import numpy as np,pandas as pd
O=pd.read_csv('orbits.csv');L=pd.read_csv('four_hour_medians.csv')
def draws(sid,n,rng):
    """period, periastron date, eccentricity, tilt, angle; matrix order: ra dec plx pmra pmdec a w node i e P T (see matrix_order.txt)"""
    r=O[O.source_id==sid].iloc[0];c=np.array(r.correlations.strip('()').split(','),float);m=int((1+np.sqrt(1+8*len(c)))/2);K=np.eye(m);k=0
    for j in range(1,m):K[:j,j]=K[j,:j]=c[k:k+j];k+=j
    ix=[10,11,9,8,6];K=K[np.ix_(ix,ix)];nm=['period','t_periastron','eccentricity','inclination','arg_periastron'];w,V=np.linalg.eigh(K)
    z=rng.normal(size=(n,5))@(V*np.sqrt(w.clip(0))).T*[r[x+'_error'] for x in nm]+[r[x] for x in nm];return z[(z[:,2]>0)&(z[:,2]<.95)]
def when(z,deg):
    P,T,e,w=z[:,0],z[:,1]+936.875,z[:,2],np.radians(z[:,4]);nu=np.radians(deg)-w;E=2*np.arctan2((1-e)**.5*np.sin(nu/2),(1+e)**.5*np.cos(nu/2));return T+(E-e*np.sin(E))/(2*np.pi)*P
cal=lambda t:pd.to_datetime(t+2457000-2440587.5,unit='D').strftime('%Y-%m-%d')
rng=np.random.default_rng(5);EV=((441738417,1655316649698547456,((1843.26,-90),(2706.57,90),(2786.02,-90),(3649.41,90)),0),(455325454,5876272416485100544,((3080.65,90),),.081),(464629838,5351690608464628224,((3043.90,90),),.0213))
for tic,sid,ev,dep in EV:
    z=draws(sid,1000000,rng);d=L[L.tic==tic];tm=d.bin.values/6+1/12;print('\nTIC',tic,'observed %.0f days'%(len(d)/6));T={s:when(z,s) for s in(-90,90)}
    for E,s in ev:
        u=T[s]+np.round((E-np.median(T[s]))/np.median(z[:,0]))*z[:,0];q=np.percentile(u,[16,50,84]);print('  dip %.2f | Gaia expects %.1f -%.1f +%.1f'%(E,q[1],q[1]-q[0],q[2]-q[1]))
    c=np.zeros(len(tm),bool)
    for s in(-90,90):
        for n in range(-9,25):q=np.percentile(T[s][:50000]+n*z[:50000,0],[16,84]);c|=(tm>q[0])&(tm<q[1])
    print('  share of the observed time inside a one-sigma window %.2f'%c.mean())
    if not dep:
        g=(T[-90]-T[90])%z[:,0];print('  time from one line-up to the other: Gaia %.1f, 68%% %.1f-%.1f, 95%% %.1f-%.1f; dips 79.45'%tuple(np.percentile(g,[50,16,84,2.5,97.5])));print('  period from dips %.2f and %.2f'%((3649.41-2706.57)/2,(2786.02-1843.26)/2));continue
    E=ev[0][0];t=T[90];k=abs(t+np.round((E-np.median(t))/np.median(z[:,0]))*z[:,0]-E)<.5;P=z[k,0];look=dict(zip(d.bin,d.left));ok=np.ones(len(P),bool)
    for m in range(-9,8):
        if m:v=np.array([look.get(i,np.nan) for i in np.floor((E+m*P)*6).astype(int)]);ok&=~(v>-dep*.35)
    print('  outer period: Gaia alone %.2f +- %.2f, with the dip date %.2f +- %.2f, with the empty data too'%(z[:,0].mean(),z[:,0].std(),P.mean(),P.std()),np.percentile(P[ok],[2.5,16,50,84,97.5]).round(1),'(kept %.2f of the draws)'%ok.mean())
    for m in(6,7,8,9):q=np.percentile(E+m*P[ok],[16,50,84]);print('   repeat %d: BTJD %.1f -%.1f +%.1f  %s'%(m,q[1],q[1]-q[0],q[2]-q[1],cal(q[1])))
