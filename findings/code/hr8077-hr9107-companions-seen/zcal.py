"""zcal.py: scale and north of the Zorro cameras (September 2021) from three pairs with Gaia DR4 positions and motions; then the companion of HR 8077 on the sky. Usage: zcal.py x y sig_rad sig_across"""
from fast import *; import csv,os
H='gaia_pairs/'
G={r['source_id']:{k:float(v) for k,v in r.items() if v and k!='source_id'} for r in csv.DictReader(open(H+'zorro_gaia.csv'))}; T={r['productID']:float(r['time_bounds_lower']) for r in csv.DictReader(open(H+'night_hr8077.csv'))}
P=[('HIP 6703','4692424016248469120','4692424020546197376',['S20210921Z0539','S20210921Z0540']),('HIP 114962','2411726704819106944','2411726704819106816',['S20210919Z0427','S20210919Z0428']),('HIP 89766','4038318261054205824','4038318265394885760',['S20210919Z0359','S20210919Z0360'])]
cen=lambda Z,c:Z-np.median(Z[R>(.49 if c=='r' else .66)]); CM={}
for c,lam,px in (('r',832e-9,.0100),('b',562e-9,.0095)):
    F=Fit(fc(px=px,lam=lam),.08,.6 if c=='r' else .45,4); cal=[k for k in ('S20210921Z0458','S20210921Z0479','S20210921Z0501') if os.path.exists(D+k+c+'.npz')]
    if not cal: continue
    C=cen(load([k+c for k in cal]),c); rows=[]
    for n,p,s,fs in P:
        a,b=G[p],G[s]
        for f in fs:
            if not os.path.exists(D+f+c+'.npz'): continue
            dt=(T.get(f+c,T.get(f+'r'))-57936.875)/365.25; cd=np.cos(np.radians(a['dec'])); E=(b['ra']-a['ra'])*cd*3.6e6+(b['pmra']-a['pmra'])*dt; N=(b['dec']-a['dec'])*3.6e6+(b['pmdec']-a['pmdec'])*dt; sep=np.hypot(E,N); sg=-1 if c=='r' else 1; X0,Y0=sg*N/1e3/px,-E/1e3/px
            Z=np.load(D+f+c+'.npz')['PS']; y=F.q(cen(Z.mean(0),c),C); w=F.B@F.lin(F.B,y,np.ones(len(y))); d=y-w; g=np.arange(-12,12.01,.5); A=((np.exp(2j*np.pi*F.v[:,None]*(Y0+g)[None])*(d*w)[:,None]).T@np.exp(2j*np.pi*F.u[:,None]*(X0+g)[None])).real; j=np.unravel_index(A.argmax(),A.shape)
            q=F.run(y,X0+g[j[1]],Y0+g[j[0]],.4); l=np.hypot(*q[:2]); an=(np.degrees(np.arctan2(-q[1],sg*q[0]))-np.degrees(np.arctan2(E,N))+90)%180-90; print('%-10s %s%s Gaia sep %.1f mas PA %.2f | (%.2f,%.2f) r %.2f length %.3f px -> %.4f mas/px, header angle minus Gaia %.2f'%(n,f,c,sep,np.degrees(np.arctan2(E,N))%360,*q,l,sep/l,an),flush=True); rows.append((q[0],q[1],N,E))
    if rows:
        r=np.array(rows); X,S=r[:,:2],r[:,2:]; A=np.vstack([np.column_stack([sg*X[:,0],sg*X[:,1]]),np.column_stack([-X[:,1],X[:,0]])]); a,b=np.linalg.lstsq(A,np.r_[S[:,0],S[:,1]],rcond=None)[0]; M=np.array([[sg*a,sg*b],[b,-a]]); print('  ',c,'one scale + rotation: %.4f mas/px, turn %.2f deg, misfits (mas)'%(np.hypot(a,b),np.degrees(np.arctan2(b,a))),np.round(np.hypot(*(X@M.T-S).T),1).tolist()); CM[c]=M
if len(sys.argv)>4 and 'r' in CM:
    v=np.array([float(sys.argv[1]),float(sys.argv[2])]); sr,sa=float(sys.argv[3]),float(sys.argv[4]); u=v/np.hypot(*v); rng=np.random.default_rng(1); O=[]
    for k in range(4000): q=v+u*rng.normal(0,sr)+np.array([-u[1],u[0]])*rng.normal(0,sa); n,e=CM['r']@q*(1+rng.normal(0,.004)); O.append((np.hypot(n,e),np.degrees(np.arctan2(e,n))%360+rng.normal(0,.3)))
    O=np.array(O); print('HR 8077 companion: %.1f +- %.1f mas, PA %.1f +- %.1f'%(O[:,0].mean(),O[:,0].std(),O[:,1].mean(),O[:,1].std()))
