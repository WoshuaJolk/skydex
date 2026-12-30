"""practice: only the shape across the columns. v = most light in any 3x3 patch beyond what the other columns of the same rows say, in units of the page's height"""
from pair import *
def values(L,A,level,n=200,seed=11):
    rng=np.random.default_rng(seed); out={}
    for name,mk in(('nothing',None),('line',line),('hit',hit)):
        o=[]; t=0
        while len(o)<n and t<5000:
            t+=1; i=int(rng.choice(66)); r=rng.uniform(300,3800); lv=np.median(L.R.S[i][int(r)-20:int(r)+21])
            if lv<.5*level: continue
            u=L.place(i,r,A,mk(A) if mk else None,rng)
            if u: o.append((u['patch'],u['epatch'],u['E'],*u['T']))
        out[name]=np.array(o)
    return out
if __name__=='__main__':
    n,o,A,level=sys.argv[1],sys.argv[2],float(sys.argv[3]),float(sys.argv[4]); R,O=Raw2(n),Raw2(o); W,F,K=star(n); Wo,Fo,Ko=star(o); L=Pair(R,O,W,F,Wo,Fo); V=values(L,A,level)
    for k,v in V.items(): print(n,o,A,k,'v 5 25 50 75 95 of 100',np.percentile(v[:,0],[5,25,50,75,95]).round(2),'own error, middle %.2f'%np.median(v[:,1]),'| E 5 50 95',np.percentile(v[:,2],[5,50,95]).round(2))
    for m in(.4,.5,.6,.7): print('  mark %.1f: nothing or line above: %.1f %%, %.1f %%; hit above: %.1f %%'%(m,*[100*(V[k][:,0]>=m).mean() for k in('nothing','line','hit')]))
