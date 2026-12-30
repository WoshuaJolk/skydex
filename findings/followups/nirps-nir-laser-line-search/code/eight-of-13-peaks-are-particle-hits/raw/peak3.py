"""one peak, by the rule of 15:01 UTC: peak3.py FILE PARTNER START_PARTNER COLOR HEIGHT"""
from streak import *
n,o,z0=sys.argv[1:4]; lam,A=float(sys.argv[4]),float(sys.argv[5]); R,O=Raw2(n),Raw2(o); W,F,K=star(n); Wo,Fo,Ko=star(o); L=Pair(R,O,W,F,Wo,Fo); at=R.rows_of(lam); lev=[float(np.median(np.r_[R.S[i][int(r)-25:int(r)-7],R.S[i][int(r)+8:int(r)+26]])) for i,r in at]; h=fits.open(files(n)[2])[0].header; TX=float(h.get('EXPTIME')); print('FILE',n,'partner',o,'color',lam,'height',A,'exposure %.0f s'%TX,'| orders, rows, light:',[(i,round(r,1),round(l,1)) for (i,r),l in zip(at,lev)],'| law scatter %.2f %.2f'%(R.fit[2],O.fit[2]))
V=values2(L,A,max(lev)); part=lambda v:(v[:,0]>=.4)&(abs(v[:,2])<=2); a,b,c=[part(V[k]).mean() for k in('hit','streak','nothing')]; low=max((V[k][:,0]<.25).mean() for k in('hit','streak')); li=(V['line'][:,0]<.25).mean(); ok=a>=.9 and b>=.9 and low<=.02 and li>=.75
print('test: hits %.1f %%, streaks %.1f %% called particle, at most %.1f %% of them light; planted light called light %.1f %%; untouched places called particle %.1f %% ->'%(100*a,100*b,100*low,100*li,100*c),'PASSED' if ok else 'NOT PASSED')
if ok:
    np.set_printoptions(linewidth=200,suppress=True); g=lambda q,rows,cols:np.array(np.load(f'raw/r{int(q)}/start.npy',mmap_mode='r')[rows[0]:rows[-1]+1,cols[0]:cols[-1]+1],float)
    for (i,r),l in zip(at,lev):
        u=L.place(i,r,A)
        if u is None: print('order',i,'no measure'); continue
        t,k,c,Z,hot=total(u,A); print('order',i,'light %.1f | t = %.2f from %d pixels, middle at row %+.1f ->'%(l,t,k,c),'PARTICLE' if t>=.4 and abs(c)<=2 else 'SPREAD LIKE LIGHT' if t<.25 else "can't tell"); q=Z[abs(u['x'])<=6]; print((q/max(np.nanmax(abs(q)),1e-9)*100).astype(int))
        if not k: continue
        r1=int(round(r)); rows=np.arange(r1-28,r1+29); d=g(n,rows,u['cols'])-g(z0,rows,u['cols']); d=d-np.median(d,0)[None]; d=d-np.median(d,1)[:,None]; near=abs(u['x'])<=7; sd=1.48*np.median(abs(d[~near])); w=Z[hot]; T=d[hot]/w; e=sd*np.sqrt(len(w))/w.sum(); m=np.average(T,weights=w); print('jump: start value / slope = %.0f +- %.0f s, brightest pixels %s ->'%(m,e,T[np.argsort(-w)][:8].round(0).tolist()),'JUMP' if abs(m)>=5*e else 'no jump','| moment %.0f s after the start'%(TX*TX/(6*m+3*TX) if 6*m+3*TX>TX else np.nan))
