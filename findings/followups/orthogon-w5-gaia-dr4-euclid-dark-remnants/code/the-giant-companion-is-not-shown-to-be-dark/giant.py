"""The giant: joint fit of raw passes and speeds with several parallax corrections, dropped blocks, planted orbits, and the same ratio in thousands of ordinary giants."""
from lit import *
from multiprocessing import Pool
import warnings;warnings.filterwarnings('ignore')
Z0=.055
KIN=(('two equal normal stars','pair',0),('three equal normal stars','three',0),('one normal star','single',0),('normal star + .8 white dwarf','wdms',.8),('normal star + 1.2 white dwarf','wdms',1.2))
def ratio(d,x,pr):
    c0,x0=fit(d,[x],'dark',pr);B=np.arange(.8,1.161,.02);Z=[];y=x0;P=[]
    for b in B:c,y=fit(d,[y],'free',pr,b=b);Z.append(c);P.append(res(y,d,'free',pr,b=b,full=True)[2][4])
    Z=np.array(Z);j=int(np.clip(Z.argmin(),2,len(B)-3));s=slice(j-2,j+3);pc=np.polyfit(B[s]-B[j],Z[s],2);b=B[j]-pc[1]/2/pc[0];return b,pc[0]**-.5,c0-(pc[2]-pc[1]**2/4/pc[0]),x0,c0,np.interp(b,B,P)
def base_(z,pr):
    d,c,x=prep('giant',pr);d['zp']=z;c,x=fit(d,[x],'dark',pr);d['plx']=res(x,d,'dark',pr,full=True)[2][4];return d,x
def A(a):
    z,pr=a;d,x=base_(z,pr);b,s,dc,x0,c0,pf=ratio(d,x,pr);d['plx']=pf;o='correction %.3f host %.2f: sky/speed ratio %.3f +- %.3f, dark costs %.1f | dark: companion %.2f, parallax %.3f, free: parallax %.3f'%(z,pr[0],b,s,dc,x0[6],res(x0,d,'dark',pr,full=True)[2][4],pf)
    for lab,k,W in KIN:c,y=alts(d,x0,k,pr,W);o+='\n     %-30s against dark %+6.1f companion %.2f host %.2f ratio %.3f'%(lab,c-c0,y[6],y[7],res(y,d,k,pr,W,full=True)[5])
    return o
def blk(a):          # drop a block of time from both data sets
    j=a;pr=MH['giant'];d,x=base_(Z0,pr);q=np.quantile(d['t'],np.linspace(0,1,13));lo,hi=q[j],q[j+1];k=(d['t']<lo)|(d['t']>=hi);kv=(d['tv']<lo)|(d['tv']>=hi);e=dict(d);n=len(d['t'])
    for w in d:
        if isinstance(d[w],np.ndarray) and len(d[w])==n:e[w]=d[w][k]
    for w in('tv','v','sv'):e[w]=d[w][kv]
    return ratio(e,x,pr)[:3]
def plant(a):
    kind,seed,d,x=a;pr=MH['giant'];r=res(x,d,kind,pr,full=True);g=np.random.default_rng(seed);sa,sv=np.hypot(d['s'],d['ja']),np.hypot(d['sv'],d['jv']);e=dict(d);e['y']=d['y']-r[0]*sa+g.normal(0,1,len(sa))*sa;e['v']=d['v']-r[1]*sv+g.normal(0,1,len(sv))*sv;return ratio(e,x,pr)[:3]
if __name__=='__main__':
    with Pool(9) as p:
        for o in p.imap(A,[(z,q['giant']) for z in(0.,.028,.050,.055,.0615,.067) for q in(MH,ME)]):print(o,flush=True)
        D=np.array(p.map(blk,range(12)));print('drop one twelfth of the time: ratio',D[:,0].round(3).tolist(),'leave-out error %.3f, dark costs %.1f to %.1f'%(np.sqrt(11/12*np.sum((D[:,0]-D[:,0].mean())**2)),D[:,2].min(),D[:,2].max()),flush=True)
        d,x=base_(Z0,MH['giant']);b=ratio(d,x,MH['giant']);xp=alts(d,x,'pair',MH['giant'])[1]
        for k,y in(('dark',x),('pair',xp)):
            D=np.array(p.map(plant,[(k,s,d,y) for s in range(100)],chunksize=4));print('planted',k,'ratio %.3f scatter %.3f; dark costs as much as in the real data (%.1f) with ratio below 1: %d of 100'%(D[:,0].mean(),D[:,0].std(),b[2],((D[:,2]>=b[2])&(D[:,0]<1)).sum()),flush=True)
    import zp
    q=zp.base&(zp.MG<1.)&(zp.m<.7)&(zp.g>10)&(zp.g<13)&(zp.rel<.05);r=zp.a0/zp.a1/(zp.p+.053);er=np.hypot(zp.rel,zp.ep/(zp.p+.053));n=((r-1)/er)[q];print('ordinary giants with small companions (%d, same error of the ratio): scatter/error %.2f, share more than 2 sigma below 1: %.3f'%(q.sum(),1.48*np.median(abs(n-np.median(n))),np.mean(n<-2)))
    j=list(zp.S).index('2917354822118727680');print('the giant from the Gaia table with .055: ratio %.3f +- %.3f'%(zp.a0[j]/zp.a1[j]/(zp.p[j]+.055),np.hypot(zp.rel[j],zp.ep[j]/(zp.p[j]+.055))))
