"""small pictures of the eight decided peaks, so that anybody can recompute the verdicts: FILE PARTNER COLOR HEIGHT per line in look/list-stamps.txt -> stamps.npz-free table stamps.csv"""
import sys,json,csv; from streak import *
rows_out=[]; info=[]
for l in open('look/list-stamps.txt'):
    n,o,z,lam,A=l.split(); lam,A=float(lam),float(A); R,O=Raw2(n),Raw2(o); W,F,K=star(n); Wo,Fo,Ko=star(o); L=Pair(R,O,W,F,Wo,Fo); at=R.rows_of(lam); lev=[float(np.median(np.r_[R.S[i][int(r)-25:int(r)-7],R.S[i][int(r)+8:int(r)+26]])) for i,r in at]; i,r=at[int(np.argmax(lev))]; h=fits.open(files(n)[2])[0].header; u=L.place(i,r,A); t,k,c,Z,hot=total(u,A); x=u['x']; ref=(abs(x)>=8)&(abs(x)<=25); sg=1.48*np.median(abs(Z[ref]),0)
    g=lambda q,rows,cols:np.array(np.load(f'raw/r{int(q)}/start.npy',mmap_mode='r')[rows[0]:rows[-1]+1,cols[0]:cols[-1]+1],float); r1=int(round(r)); rr=np.arange(r1-28,r1+29); d=g(n,rr,u['cols'])-g(z,rr,u['cols']); d=d-np.median(d,0)[None]; d=d-np.median(d,1)[:,None]; sd=1.48*np.median(abs(d[~(abs(x)<=7)])); share=u['P'][abs(x)<=4].mean(0)
    info.append(dict(peak=lam,strip=int(i),row=round(r,2),first_column=int(u['cols'][0]),page_light=float(u['page']),exposure=float(h['EXPTIME']),program=h.get('PROG_ID') or h.get('ESO OBS PROG ID'),date=h['DATE-OBS'],start_error=float(sd),t=t,file=n)); print(info[-1],flush=True)
    for a in np.flatnonzero(abs(x)<=7):
        for b in range(len(u['cols'])): rows_out.append((lam,round(float(x[a]),2),int(u['cols'][b]),round(float(Z[a,b]),4),round(float(sg[b]),4),round(float(d[a,b]),2),round(float(share[b]/share.max()),3),int(hot[a,b])))
w=csv.writer(open('stamps.csv','w'),lineterminator='\n'); w.writerow('peak_A rows_from_peak column excess its_error start_value_excess star_light_share counted'.split()); w.writerows(rows_out); json.dump(info,open('stamps.json','w'),indent=1)
