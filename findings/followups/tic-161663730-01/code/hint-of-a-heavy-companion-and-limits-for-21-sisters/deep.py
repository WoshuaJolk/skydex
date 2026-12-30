# closer look at one star: template width, halves of the data, leaving out one visit, 2000 wrong orbits, outer and inner lines, start time
import swing as Q; from swing import *
def go(i,N=2000):
    x=[t for t in json.load(open('targets.json')) if t['id']==i][0]; b=lambda L:K[L.max(0).argmax()]; gain=lambda G:G.max()-G[:,list(K).index(0)].max(); d=load(x['gaia']); s=d[1].sum(0); L=np.where(s>0,s*s/d[2].sum(0)/2,0); vc=V[L.argmax()]; ph=shape(x,d[0]); G=grid(d,ph,vc); print(i,'all visits: swing %+.0f, gain %.1f, visits %d'%(b(G),gain(G),len(ph)))
    p=np.exp(G-G.max()).sum(0); p/=p.sum(); print('  likelihood 2.5-97.5%%: %s'%np.interp([.025,.5,.975],np.cumsum(p),K).round(1))
    o=np.argsort(d[0]); sub=lambda k:tuple(z[k] for z in d); 
    for nm,k in(('first half',o[:len(o)//2]),('second half',o[len(o)//2:]),('even visits',o[::2]),('odd visits',o[1::2]),('approaching half of the orbit',np.where(ph>0)[0]),('receding half',np.where(ph<0)[0])):
        q=sub(k); g=grid(q,ph[k],vc); s_=q[1].sum(0); print('  %-30s swing %+.0f gain %.1f | mean speed of these visits %.0f'%(nm,b(g),gain(g),V[np.where(s_>0,s_**2/q[2].sum(0),0).argmax()]))
    J=[b(grid(sub(np.delete(np.arange(len(ph)),j)),np.delete(ph,j),vc)) for j in range(len(ph))]; print('  leaving out one visit: %d to %d'%(min(J),max(J)))
    for f in(.5,.75,1.5,2.):
        Q.tmpl=lambda w,v,f=f:-sum(a/(1+(((w/(1+v/C))-l)/(.09*f))**2)*.55+a*np.exp(-(((w/(1+v/C))-l)/(.05*f))**2/2)*.25 for a,l in zip(AM,LN)); e=load(x['gaia']); g=grid(e,ph,vc); print('  lines %.2f times as wide: swing %+.0f gain %.1f (fit %.0f)'%(f,b(g),gain(g),g.max()))
    rng=np.random.default_rng(11); w=[]; 
    for _ in range(N): g=grid(d,shape(x,d[0],x['P']*(1+rng.uniform(-.2,.2)),rng.uniform(0,x['P'])),vc); w.append((b(g),gain(g)))
    w=np.array(w); print('  %d wrong orbits: swing as large %.4f, gain as large %.4f'%(N,(abs(w[:,0])>=abs(b(G))).mean(),(w[:,1]>=gain(G)).mean()))
if __name__=='__main__': go(sys.argv[1])
