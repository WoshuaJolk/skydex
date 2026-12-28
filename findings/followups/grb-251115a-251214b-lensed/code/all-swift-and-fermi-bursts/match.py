"""How well do gamma-ray bursts seen by Swift match bursts seen by Fermi?
  python match.py pair     GRB 251115A (Fermi) against GRB 251214B and its closest rivals (Swift); downloads about 22 MB
  python match.py swift    every Swift burst against GRB 251115A; 1.7 GB     -> swift_scores.csv
  python match.py fermi    every Fermi burst against GRB 251214B; about 7 GB -> fermi_scores.csv; and against GRB 251115A -> fermi_vs_fermi.csv
  python match.py pairs    all Swift bursts against all Fermi bursts, after the two steps above -> pairs_0.csv
  python match.py sample   counts from pairs_0.csv, with hardness -> pairs_at_the_bar.csv, same_burst.csv, entry_sample.csv
  python match.py curves   the light curves of the figure -> curves.csv
Files come from NASA's HEASARC archive on Amazon and are kept in ./cache. Needs numpy and astropy."""
import csv, glob, math, os, sys, time, urllib.request, warnings
import numpy as np
from astropy.io import fits
warnings.filterwarnings('ignore')
HERE=os.path.dirname(os.path.abspath(__file__)); CACHE=os.environ.get('GRB_CACHE',os.path.join(os.getcwd(),'cache')); BUCKET='https://nasa-heasarc.s3.amazonaws.com/'
DT=.064; N=200; STEP=.016; START=-1.5; LEN=N*DT      # template: 200 bins of 64 ms = 50 of 256 ms, from 1.5 s before to 11.3 s after the trigger
BAR256,BAR64=.9662,.8738                              # the two cuts of the parent entry

def get(path):
    f=os.path.join(CACHE,path.split('/')[-1])
    if not os.path.exists(f):
        os.makedirs(CACHE,exist_ok=True)
        for k in range(5):
            try: b=urllib.request.urlopen(urllib.request.Request(BUCKET+path,headers={'User-Agent':'generic-astro-client/1.0'}),timeout=60).read(); break
            except Exception as e:
                if k==4: raise
                time.sleep(5*(k+1))
        with open(f+'.part','wb') as o: o.write(b)
        os.replace(f+'.part',f)
    return f
def table(name):
    with open(os.path.join(HERE,name)) as f: return list(csv.DictReader(f))
num=lambda x: float(x) if x not in ('',None) else None

def background(t,y,a,b,before=(20,4),after=(12,24)):
    """straight line through the counts shortly before and after the burst (a to b)"""
    k=np.isfinite(y)&(((t>a-before[0])&(t<a-before[1]))|((t>b+after[0])&(t<b+after[1])))
    if k.sum()<60: k=np.isfinite(y)&((t<a-2)|(t>b+2))
    if k.sum()<60: return np.full(len(y),np.nanmedian(y))
    return np.polyval(np.polyfit(t[k],y[k],1),t)
def swift(row,sides={},channels=slice(None)):
    """raw 64 ms counts of the Swift-BAT detectors: start time, counts, background"""
    f=get(f"swift/data/obs/{row['path']}/bat/rate/sw{row['path'].split('/')[1]}brtms.lc.gz")
    with fits.open(f) as h:
        d=h[1].data; t=np.asarray(d['TIME'],float); c=np.asarray(d['COUNTS'],float)[:,channels].sum(1); trig=h[1].header.get('TRIGTIME') or h[0].header.get('TRIGTIME')
    t=t-(num(row['met']) or trig); a,b=float(row['start']),float(row['stop']); k=(t>a-60)&(t<b+60); t,c=t[k],c[k]
    if len(t)<400: return None
    i=np.rint((t-t[0])/DT).astype(int); y=np.full(i.max()+1,np.nan); y[i]=c; x=t[0]+(np.arange(len(y))+.5)*DT
    return t[0],y,background(x,y,a,b,**sides),a,b
def photons(burst='bn251115139',dets=('n6','n7','n8'),year=2025,emin=15,emax=350):
    """Fermi-GBM GRB 251115A from single photons"""
    ev=[]
    for d in dets:
        with fits.open(get(f'fermi/data/gbm/bursts/{year}/{burst}/current/glg_tte_{d}_{burst}_v00.fit')) as h:
            e=h['EBOUNDS'].data; mid=np.sqrt(e['E_MIN']*e['E_MAX']); ch=e['CHANNEL'][(mid>=emin)&(mid<emax)]; q=h['EVENTS'].data; t=np.asarray(q['TIME'],float)-h[0].header['TRIGTIME']
            ev.append(t[(q['PHA']>=ch.min())&(q['PHA']<=ch.max())&(t>-60)&(t<100)])
    t0=START-800*DT; y=np.histogram(np.concatenate(ev),t0+np.arange(2301)*DT)[0].astype(float); x=t0+(np.arange(len(y))+.5)*DT
    return t0,y,background(x,y,0.,13.8)
def ctime(row,channels=(1,2,3,4)):
    """Fermi-GBM counts, 13-296 keV (channels 1 to 4, split at 50 keV), of the best placed detectors, put on 64 ms bins"""
    if os.environ.get('GRB_NPY'):                    # already binned copies
        c=np.load(os.path.join(os.environ['GRB_NPY'],row['burst']+'.npy')).astype(float)[:,list(channels)].sum(1); t0=float(row['t0'])
    else: t0,c=ctime_raw(row,channels)
    a=min(num(row['t90_start']) or 0.,0.); b=(num(row['t90_start']) or 0.)+(num(row['t90']) or 20.); x=t0+(np.arange(len(c))+.5)*DT
    return t0,c,background(x,c,a,b),a,b
def ctime_raw(row,channels):
    tot=None; y='20'+row['burst'][2:4]; t0=float(row['t0'])
    for d,v in (x.split('_') for x in row['detectors'].split()):
        with fits.open(get(f"fermi/data/gbm/bursts/{y}/{row['burst']}/current/glg_ctime_{d}_{row['burst']}_{v}.pha")) as h:
            s=h['SPECTRUM'].data; tr=h[0].header['TRIGTIME']; a=np.asarray(s['TIME'],float)-tr; e=np.asarray(s['ENDTIME'],float)-tr; c=np.asarray(s['COUNTS'],float)[:,list(channels)].sum(1)
        edges=t0+np.arange(int(360/DT)+1)*DT; r=np.diff(np.interp(edges,np.append(a,e[-1]),np.append(0,np.cumsum(c)))); tot=r if tot is None else tot+r
    return t0,tot

def unit(w): w=w-w.mean(-1,keepdims=True); s=np.sqrt((w*w).sum(-1,keepdims=True)); return w/np.where(s>0,s,1)
def fine(net): n=len(net); return np.interp(np.arange(4*n+1)/4,np.arange(n+1),np.append(0,np.cumsum(np.nan_to_num(net))))   # running sum every 16 ms
def cut(cum,first,n,width):
    """n bins of the given width (in 64 ms bins) from a running sum, starting at positions first (counted in steps of 16 ms)"""
    return np.diff(cum[np.asarray(first)[...,None]+4*width*np.arange(n+1)],axis=-1)
def shifts(t0,n,lo,hi):
    """window positions, 16 ms apart, that start between lo and hi and lie inside the data"""
    return np.arange(4*max(0,int(np.floor((lo-t0)/DT))),4*min(n-N,int(np.ceil((hi-t0)/DT)))+1)
def signal(net,tot):
    """share of the variance that is not photon noise"""
    v=np.var(net,axis=-1); return np.clip((v-tot.mean(-1))/np.where(v>0,v,1),0,1)
def near(k,n): q=k+np.arange(-19,20); return q[(q>=0)&(q<=4*(n-N))]      # within 0.3 s
def template(curve,first=None):
    t0,y,bg=curve[:3]; p=4*round((START-t0)/DT) if first is None else first; net=cut(fine(y-bg),p,N,1); s=net.reshape(50,4).sum(1); return dict(r256=unit(s),r64=unit(net),signal=float(signal(s,cut(fine(y),p,50,4))))
def best(T,curve):
    """slide the curve under the template: highest r at 256 ms, then the highest r at 64 ms within 0.3 s of it"""
    t0,y,bg,a,b=curve; c=fine(y-bg); p=shifts(t0,len(y),a-LEN,b)
    if len(p)==0: return None
    W=cut(c,p,50,4); r=unit(W)@T['r256']; k=int(np.argmax(r)); r6=unit(cut(c,near(p[k],len(y)),N,1))@T['r64']; j=p[k]//4
    return dict(r256=float(r[k]),r64=float(r6.max()),shift=t0+p[k]*STEP-START,net=float(W[k].sum()),signal=float(signal(W[k],cut(fine(y),p[k],50,4))),gap=int((~np.isfinite(y[j:j+N])).sum()),first=p[k])

if __name__=='__main__':
    todo=sys.argv[1] if len(sys.argv)>1 else 'pair'; S=table('swift_bursts.csv'); T=template(photons()); print('GRB 251115A (Fermi): share of signal at 256 ms %.3f'%T['signal'])
    B=swift(next(r for r in S if r['grb']=='251214B')); P=best(T,B); print('251214B  r256 %.4f  r64 %.4f'%(P['r256'],P['r64']))
    if todo=='pair':
        for g in ('111103A','161202A','060927','070508','140713A'): o=best(T,swift(next(r for r in S if r['grb']==g))); print('%-8s r256 %.4f  r64 %.4f'%(g,o['r256'],o['r64']))
        t0,y,bg,a,b=B; p=shifts(t0,len(y),a-LEN,b)[::4]; r=unit(cut(fine(y-bg),p,50,4))@T['r256']; r6=unit(cut(fine(y-bg),p,N,1))@T['r64']; print('251214B with shifts by whole 64 ms bins only: r256 %.4f  r64 %.4f'%(r.max(),r6.max()))
        with fits.open(get('swift/data/obs/2025_12/01423875000/bat/products/sw01423875000bevms.lc.gz')) as h: t=np.asarray(h[1].data['TIME'],float)-h[1].header['TRIGTIME']; c=np.asarray(h[1].data['RATE'],float).sum(1)*DT
        k=(t>-70)&(t<77); t,c=t[k],c[k]; y=np.full(int(np.rint((t[-1]-t[0])/DT))+1,np.nan); y[np.rint((t-t[0])/DT).astype(int)]=c; o=best(T,(t[0],y,np.zeros(len(y)),a,b)); print('251214B, mask-weighted Swift rates: r256 %.4f  r64 %.4f'%(o['r256'],o['r64']))
    if todo=='swift':
        with open('swift_scores.csv','w') as f:
            f.write('grb,r256,r64,shift_s,net_counts,signal,gap_bins\n')
            for r in S:
                c=swift(r); o=best(T,c) if c else None
                if o: f.write('%s,%.4f,%.4f,%.3f,%.0f,%.4f,%d\n'%(r['grb'],o['r256'],o['r64'],o['shift'],o['net'],o['signal'],o['gap']))
    if todo in('fermi','pairs','curves'): F=table('fermi_bursts.csv'); T2=template(B,P['first']); print('GRB 251214B (Swift): share of signal at 256 ms %.3f'%T2['signal'])
    if todo=='fermi':
        with open('fermi_scores.csv','w') as f, open('fermi_vs_fermi.csv','w') as f2:
            for g in (f,f2): g.write('burst,r256,r64,shift_s,net_counts,signal\n')
            for r in F:
                c=ctime(r)
                for g,o in ((f,best(T2,c)),(f2,best(T,c))):
                    if o: g.write('%s,%.4f,%.4f,%.3f,%.0f,%.4f\n'%(r['burst'],o['r256'],o['r64'],o['shift'],o['net'],o['signal']))
    if todo=='curves':       # net counts per 256 ms bin, lined up with GRB 251115A (Fermi)
        pick=lambda L,k,v: next(r for r in L if r[k]==v); tpl=photons(); cols={}; t111=swift(pick(S,'grb','111103A')); f909=ctime(pick(F,'burst','bn200909168'))
        for name,c,p in (('fermi_251115A',tpl,4*round((START-tpl[0])/DT)),('swift_251214B',B,P['first']),('swift_111103A',t111,best(T,t111)['first']),('fermi_200909168',f909,best(T2,f909)['first'])): cols[name]=cut(fine(c[1]-c[2]),p,50,4); cols[name+'_error']=np.sqrt(cut(fine(c[1]),p,50,4))
        with open('curves.csv','w',newline='') as f: w=csv.writer(f); w.writerow(['seconds']+list(cols)); w.writerows(['%.3f'%(START+(i+.5)*4*DT)]+['%.1f'%v[i] for v in cols.values()] for i in range(50))
    if todo=='pairs':
        part,of=[int(x) for x in (sys.argv[2] if len(sys.argv)>2 else '0/1').split('/')]; G=[template(ctime(r)) for r in F]; A=np.array([g['r256'] for g in G],np.float32); sg=np.array([g['signal'] for g in G]); trig=np.array([float(r['trigger']) for r in F])
        with open(f'pairs_{part}.csv','w') as out, open(f'pairs_done_{part}.csv','w') as fin:
            out.write('grb,burst,r256,r64,signal_swift,signal_fermi,seconds_apart\n'); fin.write('grb,bright_enough_partners\n')
            for r in S[part::of]:
                c=swift(r)
                if not c: continue
                t0,y,bg,a,b=c; cn,cy=fine(y-bg),fine(y); p=shifts(t0,len(y),a-LEN,b)
                if len(p)==0: continue
                top=np.full(len(G),-1.,np.float32); at=np.zeros(len(G),int); far=np.arange(len(G))
                for q in range(0,len(p),4000):
                    X=unit(cut(cn,p[q:q+4000],50,4)).astype(np.float32)@A.T; k=X.argmax(0); v=X[k,far]; u=v>top; top[u]=v[u]; at[u]=k[u]+q
                uq,inv=np.unique(at,return_inverse=True); ss=signal(cut(cn,p[uq],50,4),cut(cy,p[uq],50,4))[inv]; met=num(r['met']); gap=np.full(len(G),1e9) if met is None else met-trig
                fin.write('%s,%d\n'%(r['grb'],(np.sqrt(ss*sg)>=BAR256).sum())); fin.flush()
                for g in np.where((top>=.95)|(np.abs(gap)<300))[0]: out.write('%s,%s,%.4f,%.4f,%.4f,%.4f,%.0f\n'%(r['grb'],F[g]['burst'],top[g],(unit(cut(cn,near(p[at[g]],len(y)),N,1))@G[g]['r64']).max(),ss[g],sg[g],gap[g]))
                out.flush()
    if todo=='sample':
        S={r['grb']:r for r in S}; F={r['burst']:r for r in table('fermi_bursts.csv')}; grb={b for b in F if F[b]['class']=='GRB'}; R=[r for f in sorted(glob.glob('pairs_[0-9].csv')) for r in csv.DictReader(open(f)) if r['burst'] in grb]; done={r['grb'] for f in sorted(glob.glob('pairs_done_[0-9].csv')) for r in csv.DictReader(open(f))}
        same=[r for r in R if abs(float(r['seconds_apart']))<300]; bar=[r for r in R if abs(float(r['seconds_apart']))>=300 and (r['grb'],r['burst'])!=('251214B','bn251115139') and float(r['r256'])>=BAR256 and float(r['r64'])>=BAR64]
        t=lambda x: num(x) if num(x) is not None else -1
        sS={g for g in done if 6<=t(S[g]['t90'])<=25}; sF={b for b in grb if 6<=t(F[b]['t90'])<=25 and t(F[b]['fluence'])>=2.5e-6}; e=[r for r in bar if r['grb'] in sS and r['burst'] in sF]       # the sample cuts of the parent entry
        print('unrelated pairs',len(done)*len(grb)-len(same)-1,'at the bar',len(bar)); print('entry-like sample: unrelated pairs',len(sS)*len(sF)-sum(r['grb'] in sS and r['burst'] in sF for r in same)-1,'at the bar',len(e))
        T={}
        def net(t0,y,a,b,p): x=t0+(np.arange(len(y))+.5)*DT; return cut(fine(y-background(x,y,a,b)),p,1,N)[0]
        def fermi(b):          # template, hardness (above / below 50 keV), two pulses? (two peaks of 35% or more with a dip to 20% or less between them)
            if b not in T:
                c=ctime(F[b]); p=4*round((START-c[0])/DT); v=[]
                for ch in ((1,2),(3,4)): q=ctime(F[b],ch); v.append(net(q[0],q[1],q[3],q[4],p))
                w=cut(fine(c[1]-c[2]),p,50,4); h=np.where(w>=.35*w.max())[0]; T[b]=template(c),v[1]/v[0],any(j-i>=6 and w[i+1:j].min()<=.2*w.max() for i in h for j in h)
            return T[b]
        def hardness(r):
            x,hf,two=fermi(r['burst']); o=best(x,swift(S[r['grb']])); v=[]
            for ch in ((0,1),(2,3)): q=swift(S[r['grb']],channels=list(ch)); v.append(net(q[0],q[1],q[3],q[4],o['first']))
            return v[1]/v[0]/hf,two
        H=np.median([hardness(r)[0] for r in same if float(r['r256'])>.95]); print('hardness ratio Swift/Fermi for one and the same burst: %.3f'%H); print('the pair, corrected: %.2f'%(hardness(dict(grb='251214B',burst='bn251115139'))[0]/H))
        for name,rows,cols in (('pairs_at_the_bar.csv',bar,'grb burst r256 r64'),('same_burst.csv',same,'grb burst r256 r64 signal_swift signal_fermi')):
            with open(name,'w',newline='') as f: w=csv.writer(f); w.writerow(cols.split()); w.writerows([r[k] for k in cols.split()] for r in rows)
        with open('entry_sample.csv','w',newline='') as f:
            w=csv.writer(f); w.writerow('grb burst r256 r64 hardness_ratio fermi_two_pulses'.split())
            for r in e: h,two=hardness(r); w.writerow([r['grb'],r['burst'],r['r256'],r['r64'],'%.3f'%(h/H),int(two)])
