"""Is the swing real? 40+ normal dwarfs, shuffled dates, planted swings, dropped visits, halves; limits on the companion"""
from vis import *
if __name__=='__main__':
    d,q,p,c=orbit();ks=[k for k in IDS if k!='l'];kd=1.593
    with Pool(9) as pp:
        T=build(pp,ks);Z=dict(zip(IDS,pp.map(measure,[(k,T,0,q,p) for k in IDS],chunksize=1)));t,v,ev,s,es,ch,sn,v0=Z['l'];print('L 64-33: visits %d S/N %.0f chi2 per pixel %.2f error per visit %.2f (Gaia table %.2f) mean speed %.1f'%(len(t),sn,np.median(ch),np.median(es),np.median(ev),v0));h=shape(q,p,t);K,e,j,g=swing(h,s,es);print('L 64-33: K %.2f +- %.2f, gain over no swing %.1f, extra noise %.2f'%(K,e,g,j))
        C=np.array([swing(shape(q,p,Z[k][0]),Z[k][3],Z[k][4])[:2] for k in ks]);x=C[:,0];print('%d normal dwarfs: mean K %+.3f, scatter %.3f (68%% half-width %.3f), median formal error %.3f, largest %.2f; scatter/formal %.2f; as large as ours: %d'%(len(ks),x.mean(),x.std(),(np.percentile(x,84)-np.percentile(x,16))/2,np.median(C[:,1]),abs(x).max(),(x/C[:,1]).std(),(abs(x)>=K).sum()))
        f=max(1,(x/C[:,1]).std());E=e*f;print('our error with that factor: %.2f'%E)
        r=np.random.default_rng(1);sh=np.array([swing(r.permutation(h),s,es)[0] for _ in range(1000)]);print('shuffled dates: scatter %.2f, as large %d of 1000'%(sh.std(),(abs(sh)>=K).sum()))
        n=len(h);dr=[swing(np.delete(h,i),np.delete(s,i),np.delete(es,i))[0] for i in range(n)];print('one visit left out: %.2f to %.2f'%(min(dr),max(dr)),'| first, second half %.2f %.2f'%(swing(h[:n//2],s[:n//2],es[:n//2])[0],swing(h[n//2:],s[n//2:],es[n//2:])[0]),'| even, odd %.2f %.2f'%(swing(h[::2],s[::2],es[::2])[0],swing(h[1::2],s[1::2],es[1::2])[0]))
        m=np.isfinite(v);print('Gaia speed table: K %.2f +- %.2f, gain %.1f'%tuple(np.array(swing(h[m],v[m],ev[m]))[[0,1,3]]));G=[swing(shape(q,p,Z[k][0])[np.isfinite(Z[k][1])],Z[k][1][np.isfinite(Z[k][1])],Z[k][2][np.isfinite(Z[k][1])])[:2] for k in ks];G=np.array(G);print('   same table, normal dwarfs: scatter %.2f, formal %.2f'%(G[:,0].std(),np.median(G[:,1])))
        for K_ in(1.593,3.):P=np.array([swing(shape(q,p,y[0]),y[3],y[4])[0] for y in pp.map(measure,[(k,T,K_,q,p) for k in ks],chunksize=2)]);print('planted %.2f in the normal dwarfs: found %.2f +- %.2f'%(K_,P.mean(),P.std()))
        res=s-K*h-np.average(s-K*h,weights=1/es**2);print('misfits beyond 2.5 sigma',[(round(2010+t[i]/365.25,2),round(res[i],1)) for i in np.where(abs(res/np.hypot(es,j))>2.5)[0]])
    a0,inc=size(p);P=q[0];
    for lab,Kx in(('measured',K),('+1 error',K+E),('-1 error',K-E),('+2 errors',K+2*E),('dark',kd)):
        a1=Kx*P*np.sqrt(1-q[1]**2)/(2*np.pi*4.74047*np.sin(np.radians(inc)));print('   %-9s K %.2f: companion %.1f Jupiters (star .336), light share if that is the true orbit %.3f'%(lab,Kx,m2(a1**3/P**2,.336)*1047.57,(1-kd/Kx)*m2(a1**3/P**2,.336)/(m2(a1**3/P**2,.336)+.336)))
    np.save('mine.npy',np.array([t,s,es,h]))
