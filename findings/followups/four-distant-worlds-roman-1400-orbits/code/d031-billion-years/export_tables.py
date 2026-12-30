# makes the published tables from the simulation outputs
import sys,csv,numpy as np; sys.path.insert(0,'.'); import ana
W=[r[:2] for r in ana.reslist(238.96,7)]; L3=[(45,2),(67,3),(112,5)]
def res(t,el,nep,m,n,lo): k=(t>=lo)&(t<=lo+10); L,vp=ana.lam(el[k]); return ana.gap(m*L-n*nep[k,0][:,None]-(m-n)*vp)
rows=[];longh=[];hold=[];Q=[];A=[];NE=[]
for g,ks in (('main','abc'),('wide','w')):
    j0=0
    for k in ks:
        t,el,nep,_=ana.load(f'data/d_{k}100.npz'); a,a0=ana.series(el,100); e10,e100=ana.exc(t,a,a0,10),ana.exc(t,a,a0,100); s3=[res(t,el,nep,m,n,0) for m,n in L3]; n=len(a0)
        for m,q in W:
            for lo in range(0,100,10):
                r=res(t,el,nep,m,q,lo)
                for i in np.where(r>=40)[0]: hold.append((g,j0+int(i),f'{m}:{q}',lo,lo+10,int(r[i])))
        T,E,N,_=ana.load(f'data/d_{k}.npz'); b,b0=ana.series(E,100); tl,qq=ana.lost(T,E); w=np.abs(T-1000)<=1; fin=np.nanmedian(b[w],axis=0)-b0; eg=ana.exc(T,b,b0,1000)
        d={x:np.nanmedian((a-a0)[(t>=x-1)&(t<=x)],axis=0) for x in (10,100)}
        for i in range(n): rows.append((g,j0+i,'published orbit' if g=='main' and j0+i==0 else 'copy',round(a0[i],3),round(e10[i],3),round(e100[i],3),*[int(x[i]) for x in s3],round(d[10][i],2),round(d[100][i],2),round(fin[i],2),round(eg[i],2),round(qq[:,i].min(),2),round(qq[:,i].max(),2),'' if np.isinf(tl[i]) else round(tl[i],1)))
        for m,q in W:
            for lo in range(0,1000,20):
                k2=(T>=lo)&(T<lo+20); L,vp=ana.lam(E[k2]); r=ana.gap(m*L-q*N[k2,0][:,None]-(m-q)*vp)
                for i in np.where(r>=40)[0]: longh.append((g,j0+int(i),f'{m}:{q}',lo,lo+20,int(r[i])))
        if g=='main': Q.append(qq); NE.append(N[:,1])
        j0+=n
Q=np.concatenate(Q,1); ne=NE[0]
with open('packet/code/copies.csv','w',newline='\n',encoding='utf8') as f:
    c=csv.writer(f,lineterminator='\n'); c.writerow('set copy kind a_start_au max_change_a_10myr_au max_change_a_100myr_au gap_45_2_deg gap_67_3_deg gap_112_5_deg change_a_at_10myr_au change_a_at_100myr_au change_a_at_1gyr_au max_change_a_1gyr_au lowest_q_au highest_q_au lost_at_myr'.split()); c.writerows(rows)
with open('packet/code/resonance_stays.csv','w',newline='\n',encoding='utf8') as f:
    c=csv.writer(f,lineterminator='\n'); c.writerow('set copy resonance from_myr to_myr empty_sector_deg'.split()); c.writerows(sorted(hold))
with open('packet/code/resonance_stays_1gyr.csv','w',newline='\n',encoding='utf8') as f:
    c=csv.writer(f,lineterminator='\n'); c.writerow('set copy resonance from_myr to_myr empty_sector_deg'.split()); c.writerows(sorted(longh))
with open('packet/perihelion.csv','w',newline='\n',encoding='utf8') as f:
    c=csv.writer(f,lineterminator='\n'); c.writerow('myr lowest published highest neptune'.split())
    for x in range(0,1000,10):
        w=(T>=x)&(T<x+10+(x==990)); c.writerow((x+5,round(Q[w].min(),2),round(float(np.median(Q[w][:,0])),2),round(Q[w].max(),2),round(float(np.median(ne[w])),2)))
ctl=[]
for k,far in (('c_sy99',100),('c_vp113',0),('c_c34',100)):
    t,el,nep,_=ana.load(f'data/{k}.npz'); a,a0=ana.series(el,far); ex=ana.exc(t,a,a0,t[-1]); tl,q=ana.lost(t,el); w=np.abs(t-t[-1])<=1; f=np.nanmedian(a[w],axis=0)-a0
    for i in range(len(a0)): ctl.append(({'c_sy99':'2013 SY99','c_vp113':'2012 VP113','c_c34':'D031 moved to perihelion 34 au'}[k],i,round(float(t[-1])),round(a0[i],2),round(ex[i],2),round(f[i],2),'' if np.isinf(tl[i]) else round(tl[i],1)))
with open('packet/code/controls.csv','w',newline='\n',encoding='utf8') as f:
    c=csv.writer(f,lineterminator='\n'); c.writerow('object copy run_myr a_start_au max_change_a_au change_a_at_end_au lost_at_myr'.split()); c.writerows(ctl)
h=[x for x in hold if x[0]=='main']; print(len(rows),'rows; main copies with a stay',len({x[1] for x in h}),'wide',len({x[1] for x in hold if x[0]=='wide'}),'published orbit stays',[x for x in h if x[1]==0]); print('longest run of windows', max((sum(1 for y in h if y[1]==x[1] and y[2]==x[2]),x[1],x[2]) for x in h))
from collections import Counter; print(Counter(r for _,r in {(x[1],x[2]) for x in h})); print(open('packet/perihelion.csv').read()[:300])
