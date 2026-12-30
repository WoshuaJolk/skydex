"""control: real light through the same fiber (night-sky lines), by the same rule as peak3.py: skylines.py FILE PARTNER"""
from streak import *
n,o=sys.argv[1:3]; R,O=Raw2(n),Raw2(o); W,F,K=star(n); Wo,Fo,Ko=star(o); G=Pair(R,O,W,K,Wo,Fo); q=np.where(median_filter(K,301)>300,(F-K)/np.maximum(median_filter(K,301),1),0); pk,_=find_peaks(q,height=.03,distance=12); st=lambda q:f'raw/r{int(q)}/start.npy' if q!='078' else 'look/start.npy'
import os; js=os.path.exists(st(n)) and os.path.exists(st(o)); out=[]
for k in pk:
    if np.sort(abs(pk-k))[1]<40: continue
    for i,r in R.rows_of(R.W[k]*(1+R.berv/C)):
        if np.median(R.S[i][max(0,int(r)-20):int(r)+21])<25: continue
        u=G.place(i,r,q[k])
        if u is None: continue
        t,m,c,Z,hot=total(u,q[k]); v='particle' if t>=.4 and abs(c)<=2 else 'light' if t<.25 else 'unclear'; j=np.nan
        x=abs(u['x'])<=2; on=u['P'][x].mean(0); on=on>.25*on.max(); use=hot if v=='particle' else (x[:,None]&on[None]&(Z>0))
        if js:
            r1=int(round(r)); rows=np.arange(r1-28,r1+29); g=lambda z:np.array(np.load(st(z),mmap_mode='r')[rows[0]:rows[-1]+1,u['cols'][0]:u['cols'][-1]+1],float); d=g(n)-g(o); d=d-np.median(d,0)[None]; d=d-np.median(d,1)[:,None]; w=u['D'][use]; sd=1.48*np.median(abs(d[abs(u['x'])>7])); w=np.clip(w,0,None); s=(d[use]).sum(); j=abs(s)/(sd*np.sqrt(use.sum()))
        out.append((v,j)); print(n,'%.2f'%R.W[k],'strip',i,'height %.3f excess %.2f t %.2f'%(q[k],u['E'],t),v,'start value off by %.1f errors'%j)
c={v:sum(a==v for a,_ in out) for v in('light','unclear','particle')}; print('SUM',n,o,len(out),c,'particle with a jump',sum(a=='particle' and b>=5 for a,b in out),'light with a jump',sum(a=='light' and b>=5 for a,b in out))
