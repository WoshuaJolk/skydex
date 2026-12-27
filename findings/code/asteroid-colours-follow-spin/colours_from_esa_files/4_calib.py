"""Take telescope, CCD row, date, centring error and phase angle out of the three colour numbers. No spin enters here.
model: c_k = body + G_k(fov,row,30-day bin) + L_k(fov, centring error BP and RP) + S_k(colour group)*(phase - 15 deg)   -> data/cal.parquet (residuals y1 y2 y3 and errors), out/calib.txt
Training rows: G<17, |centring error|<4.5 px, no gate, bodies with >=8 rows. The solution is then applied to all rows kept (|ce|<4.5)."""
import duckdb,numpy as np,os,sys
T=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))+'/'; c=duckdb.connect(); c.execute("set threads=1; set memory_limit='600MB'")
CE=4.5; GMAX=18; SRC=sys.argv[1]   # 'band' or 'fit'
UNIT={'band':(1,.42,.45),'fit':(1,1,1)}[SRC]
cc="j.c1,j.c2,j.c3,0 c4,j.e1,j.e2,j.e3,0 e4" if SRC=='band' else "f.c1,f.c2,f.c3,f.c4,f.e1,f.e2,f.e3,f.e4"
D=c.execute(f"""select j.sid,j.tid,j.epoch,j.fov,j."row",j.bce,j.rce,j.brate,j.wc,j.bg,j.rg,j.g,j.spo,j.ra,j."dec",j.x,j.y,j.z,j.dist,j.al,j.ac,j.acw,j.bp_x0,j.rp_x0,j.bp_nmask nmb,j.rp_nmask nmr,f.db,f.dr,f.kb,f.kr,f.chb,f.chr,{cc}
  from '{T}data/j/j_*.parquet' j join '{T}data/refit.parquet' f using(sid,tid) where j.g<{GMAX} and abs(j.bce)<{CE} and abs(j.rce)<{CE} and j.e1<0.15 and abs(j.ac)<12 and isfinite(f.c1) qualify count(*) over (partition by j.sid)>=8 order by j.sid,j.epoch""").fetchnumpy()
D={k:(np.ma.filled(v,np.nan) if np.ma.isMaskedArray(v) and v.dtype.kind=='f' else np.ma.filled(v,-1) if np.ma.isMaskedArray(v) else v) for k,v in D.items()}
a0,d0=np.radians(D['ra']),np.radians(D['dec']); uu=np.array([np.cos(d0)*np.cos(a0),np.cos(d0)*np.sin(a0),np.sin(d0)]); rr=np.array([D['x'],D['y'],D['z']])+D['dist']*uu; D['ph']=np.degrees(np.arccos(np.clip((rr*uu).sum(0)/np.sqrt((rr*rr).sum(0)),-1,1)))   # phase angle, degrees
n=len(D['sid']); us,si=np.unique(D['sid'],return_inverse=True); print('rows',n,'bodies',len(us),flush=True)
t=D['epoch']; JD=lambda y,m,d: (np.datetime64(f'{y}-{m:02d}-{d:02d}')-np.datetime64('2010-01-01')).astype(int)
breaks=[JD(2014,9,23),JD(2015,6,3),JD(2016,8,22)]          # mirror warmings
edges=[]; ends=[t.min()-1]+breaks+[t.max()+1]
for a,b in zip(ends[:-1],ends[1:]): k=max(1,int(round((b-a)/30))); edges+=list(np.linspace(a,b,k+1)[:-1])
edges=np.array(edges+[ends[-1]]); tb=np.clip(np.searchsorted(edges,t,side='right')-1,0,len(edges)-2); NT=len(edges)-1
fov=D['fov'].astype(int); row=D['row'].astype(int); cell=(fov*7+row-1)*NT+tb; NC=14*NT
q=lambda v: np.clip(((v+CE)/(2*CE)*18).astype(int),0,17); lb=fov*18+q(D['bce']); lr=fov*18+q(D['rce'])
near=np.zeros(n,bool)
for b in breaks: near|=(t>b-2)&(t<b+20)
gate=(D['bg']==4)&(D['rg']==4)
def wmean(idx,v,w,N): s=np.bincount(idx,w,N); return np.where(s>0,np.bincount(idx,w*v,N)/np.where(s>0,s,1),0)
res={}; ph=np.nan_to_num(D['ph'],nan=15.)-15
for k in (1,2,3):
    y=D[f'c{k}'].astype(float); e=np.hypot(D[f'e{k}'].astype(float),0.012*UNIT[k-1]); A=np.array([0.]*len(us)); G=np.zeros(NC); LB=np.zeros(36); LR=np.zeros(36); S=np.zeros(5); grp=np.zeros(n,int)
    med=np.median(y); good=np.isfinite(y)&(abs(y-med)<1.0)&(abs(D['ac'])<10)&~near&gate&(D['g']<17); w=good/e**2
    A=wmean(si,np.where(np.isfinite(y),y,med),w,len(us)); 
    for it in range(25):
        r=y-A[si]-G[cell]-LB[lb]-LR[lr]-S[grp]*ph
        s=1.4826*np.median(abs(r[good&np.isfinite(r)])); sc=np.sqrt(e**2+0*s); ww=np.where(good&(abs(r)<4*np.maximum(e,s)),1/e**2,0)
        G+=wmean(cell,np.nan_to_num(r),ww,NC); r=y-A[si]-G[cell]-LB[lb]-LR[lr]-S[grp]*ph
        if True: LB+=wmean(lb,np.nan_to_num(r),ww,36); LB-=np.average(LB.reshape(2,18)[:,8:10],axis=1).repeat(18); r=y-A[si]-G[cell]-LB[lb]-LR[lr]-S[grp]*ph
        if True: LR+=wmean(lr,np.nan_to_num(r),ww,36); LR-=np.average(LR.reshape(2,18)[:,8:10],axis=1).repeat(18); r=y-A[si]-G[cell]-LB[lb]-LR[lr]-S[grp]*ph
        for j in range(5):
            m=(grp==j)&(ww>0)
            if m.sum()>200: # slope inside each body: use phase minus the body's mean phase
                pm=wmean(si[m],ph[m],ww[m],len(us)); rm=wmean(si[m],r[m],ww[m],len(us)); dp=ph[m]-pm[si[m]]; S[j]+=np.sum(ww[m]*dp*(r[m]-rm[si[m]]))/np.sum(ww[m]*dp*dp)
        r=y-A[si]-G[cell]-LB[lb]-LR[lr]-S[grp]*ph; dA=wmean(si,np.nan_to_num(r),ww,len(us)); A+=dA
        if it==3:
            seen=np.bincount(si,ww>0,len(us))>0; qs=np.quantile(A[seen],[.2,.4,.6,.8]); grp=np.searchsorted(qs,A)[si]
        if it%6==0 or it==24: print(k,it,'scatter',round(s,5),'dA',round(float(np.median(abs(dA))),6),'S mmag/deg',np.round(S*1e3,2),flush=True)
    # faint bodies have no training rows: give them their own constant
    r=y-G[cell]-LB[lb]-LR[lr]-S[grp]*ph; ok=np.isfinite(r)&~near; oo=np.lexsort((r,si)); 
    st=np.searchsorted(si[oo],np.arange(len(us))); en=np.searchsorted(si[oo],np.arange(len(us)),side='right'); medA=np.array([np.nanmedian(r[oo[a:b]]) if b>a else np.nan for a,b in zip(st,en)])
    res[k]=(r-medA[si]).astype(np.float32); res[f'A{k}']=medA; cnt=np.bincount(cell,w>0,NC); res[f'bad{k}']=cnt[cell]<15
    raw=y-np.array([np.nanmedian(y[a:b]) for a,b in zip(np.searchsorted(si,np.arange(len(us))),np.searchsorted(si,np.arange(len(us)),side='right'))])[si]
    print(f'== C{k}: cells {NC}, filled {np.sum(cnt>=15)}; L_bp',np.round(LB.reshape(2,18)*1e3).astype(int).tolist(),'L_rp',np.round(LR.reshape(2,18)*1e3).astype(int).tolist())
    mad=lambda v: 1.4826*np.nanmedian(abs(v-np.nanmedian(v)))
    for a,b in ((5,12),(12,14),(14,15),(15,16),(16,17),(17,17.5),(17.5,18),(18,18.5)):
        m=(D['g']>=a)&(D['g']<b)&~near&gate
        if m.sum()>50: print(f'   G {a}-{b}: n {m.sum()} scatter/unit before {mad(raw[m])/UNIT[k-1]:.4f} after {mad(res[k][m])/UNIT[k-1]:.4f} photon {np.median(D[f"e{k}"][m])/UNIT[k-1]:.4f}')
    m=(D['g']<16)&~near&gate; print('   row medians mmag (tel0, tel1) after',[[round(1e3*float(np.median(res[k][m&(fov==f)&(row==j)])),1) for j in range(1,8)] for f in (0,1)],'before',[[round(1e3*float(np.median(raw[m&(fov==f)&(row==j)])),1) for j in range(1,8)] for f in (0,1)],flush=True)
import pyarrow as pa,pyarrow.parquet as pq
bad=near|res['bad1']|res['bad2']|res['bad3']; O=dict(sid=D['sid'],tid=D['tid'],epoch=t,fov=fov.astype(np.int8),row=row.astype(np.int8),g=D['g'].astype(np.float32),ph=D['ph'].astype(np.float32),bce=D['bce'],rce=D['rce'],bg=D['bg'],rg=D['rg'],spo=D['spo'],nmb=D['nmb'],nmr=D['nmr'],x0b=D['bp_x0'],x0r=D['rp_x0'],al=D['al'],ac=D['ac'],acw=D['acw'],brate=D['brate'],db=D['db'],dr=D['dr'],kb=D['kb'],kr=D['kr'],chb=D['chb'],chr=D['chr'],ra=D['ra'],dec=D['dec'],x=D['x'],yg=D['y'],z=D['z'],dist=D['dist'],bad=bad)
for k in (1,2,3): O[f'y{k}']=res[k]; O[f'e{k}']=D[f'e{k}'].astype(np.float32); O[f'a{k}']=res[f'A{k}'][si].astype(np.float32)
pq.write_table(pa.table(O),T+'data/cal_'+SRC+'.parquet',compression='zstd'); print('written',n,'bad',bad.sum())
