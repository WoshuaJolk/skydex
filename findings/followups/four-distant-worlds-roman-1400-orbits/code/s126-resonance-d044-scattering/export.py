# makes the published tables from the simulation outputs: python export.py OUTDIR
import sys,csv,json,numpy as np
src=open('ana.py',encoding='utf8').read().split("if __name__")[0]; exec(src)
OUT=sys.argv[1]+'/'; W=lambda f,h,r:(lambda c:(c.writerow(h.split()),c.writerows(r)))(csv.writer(open(OUT+f,'w',newline='\n',encoding='utf8'),lineterminator='\n'))
NM={'P':'published','O':'ours','S':'scan','B':'random','P100':'published','O100':'ours'}; RES={'D026':(15,2),'D044':(3,1),'S126':(5,3)}; MAIN={}
def lost(t,e):
    a,q=e[...,0],e[...,0]*(1-e[...,1]); bad=(q<15)|(a>2000)|(a<0)|(e[...,1]>=1)|~np.isfinite(a); L=bad.any(0); i=bad.argmax(0); how=lambda j:'unbound' if a[i[j],j]<0 or e[i[j],j,1]>=1 else 'a above 2,000 au' if a[i[j],j]>2000 else 'q below 15 au'; return [(round(float(t[i[j]]),2),how(j)) if L[j] else ('','') for j in range(e.shape[1])]
C=[]; H=[]
for o in ('S126','D044','D026'):
    far=o=='D026'
    for st in ('P','O','S','B')+(('P100','O100') if o=='D044' else ('M',) if o=='S126' else ()):
        t,e,nep,dE=load(f'data/{o}_{st}.npz'); L=nep[0][:,:e.shape[1]]; n=e.shape[1]; tt,a,a0=aser(t,e,far); x=exc(tt,a,a0,10); T1=int(round(t[-1])); xT=exc(tt,a,a0,T1); an=aN(nep); name='Neptune massless' if st=='M' else NM[st]; integ='ias15' if o=='D044' and '100' not in st else 'mercurius'
        RL=[RES[o]] if st=='M' else [r[:2] for r in reslist(np.median(a0),1.5,5 if far else 7,None if far else 12,an)]; g0={r:sect(t,e,L,*r,0) for r in RL}; h=np.any([g>=40 for g in g0.values()],0); lo=lost(t,e) if T1>10 else [('','')]*n
        hw=np.array([sect(t,e,L,*RES[o],w)>=40 for w in range(0,T1,10)]).sum(0) if T1>10 else ['']*n
        for j in range(n):
            cl='resonant' if h[j] else 'scattering' if x[j]>1.5 else 'neither'; C.append((o,name,j,integ,T1,round(float(e[0,j,0]),3),round(float(e[0,j,0]*(1-e[0,j,1])),3),cl,round(float(x[j]),2),round(float(xT[j]),2) if T1>10 else '',int(g0[RES[o]][j]),*lo[j],round(float((e[:,j,0]*(1-e[:,j,1])).min()),2),hw[j] if T1>10 else '',round(float(e[-1,j,0]),1) if T1>10 else '',round(float(e[-1,j,0]*(1-e[-1,j,1])),2) if T1>10 else ''))
        if T1>10:
            for w in range(0,T1,10):
                for r in RL:
                    k=int((sect(t,e,L,*r,w)>=40).sum()); (k or r==RES[o]) and H.append((o,name,w,w+10,f'{r[1]}:{r[0]}',k,n))
        MAIN[o,st]=(t,e,L)
W('copies.csv','object set copy integrator run_myr a_start_au q_start_au class_first_10myr max_change_a_10myr_au max_change_a_run_au empty_sector_deg lost_at_myr lost_how lowest_q_au windows_held a_end_au q_end_au',C); W('windows.csv','object set from_myr to_myr resonance orbits_held orbits',H)
R=[r for r in C if r[0]=='D044' and r[4]==100]; hold=lambda w:sum(h[5] for h in H if h[0]=='S126' and h[2]==w and h[4]=='3:5'); N=len(R)
W('chart.csv','myr s126_in_step_pct d044_left_pct neptune_massless_pct'.replace(' neptune_massless_pct',''),[(x,round(100*hold(x-10)/102,1),round(100*sum(r[11]=='' or r[11]>x for r in R)/N,1)) for x in range(10,101,10)])
K=json.load(open('data/ctl_names.json'))[::5]; X={'2011 US411':(3,1),'2013 UB17':(3,1),'2004 VU130':(3,1),'2013 SU100':(5,3),'1999 CX131':(5,3),'2001 YH140':(5,3),'2003 YW179':(5,3),'2007 TC434':(9,1)}; PUB={'2013 UM17':'classical','2004 SB60':'classical','2012 UN177':'classical','2004 VH131':'scattering','2015 RW245':'scattering','2003 QW113':'scattering','2007 LH38':'scattering','2008 JO41':'detached'}; Y=[]
for f,i in (('m','mercurius'),('i','ias15')):
    t,e,nep,dE=load(f'data/ctl_{f}.npz')
    for j,n in enumerate(K):
        s=slice(5*j,5*j+5); far=n in('2007 LH38','2007 TC434'); tt,a,a0=aser(t,e[:,s],far); x=exc(tt,a,a0,10); r=X.get(n,(5,3) if j<10 else (3,1)); g=sect(t,e[:,s],nep[0][:,s],*r,0); pub=PUB.get(n) or f'resonant {r[1]}:{r[0]}'
        for c in range(5): Y.append((n,pub,i,c,'resonant' if g[c]>=40 else 'scattering' if x[c]>1.5 else 'neither',f'{r[1]}:{r[0]}',int(g[c]),round(float(x[c]),2)))
W('controls.csv','object published_class integrator copy class_here resonance_tested empty_sector_deg max_change_a_10myr_au',Y)
N=[]; ST=np.load('data/n_s.npz')['el'].astype(float); nm=json.load(open('data/ctl_names.json'))
for f,l in (('h','step 0.2 yr'),('i','IAS15')):
    d=np.load(f'data/n_{f}.npz')['el'].astype(float); da=np.abs(d[...,0]-ST[...,0]).max(0); dq=np.abs(d[...,0]*(1-d[...,1])-ST[...,0]*(1-ST[...,1])).max(0)
    for j in range(10): N.append((nm[15+5*j],l,round(float(da[5*j:5*j+5].max()),4),round(float(dq[5*j:5*j+5].max()),4)))
W('step_test.csv','object compared_with largest_difference_a_au largest_difference_q_au',N)
from collections import Counter
for k,v in sorted(Counter((r[0],r[1],r[3],r[4],r[7]) for r in C).items()): print(*k,v)
for k in (('S126','P'),('S126','O'),('D044','P100'),('D026','P')): print(k,'dE max %.1e'%np.abs(load('data/%s_%s.npz'%k)[3]).max())
