"""Amendment 6 (post hoc). The public grouping code itself: hybridcluster() and seqcluster() cut unmodified from astro-datalab/nsc python/nsc_instcal_combine_cluster.py at commit 78b3141 (last commit before the DR2 paper), run with dlnpyutils of July 2020 (5e4ad6c).
ORIGINAL line:  labels[bdb] = labels2+np.max(labels)+1      CHANGED line:  labels[bdb] = labels2
In labels2 a leftover that matched centre j carries j, and a new object carries K, K+1, ... (K = number of centres), so without the offset matched leftovers join their centre and new objects stay apart.
1. a simulated star through both. 2. every unblended fast star's real measurements through both, with the star's own eps put in place of the median taken over the input. 3. what the catalogue did with leftovers that matched a centre."""
import sys,types,pickle,io,contextlib,re,csv,json,math,time,collections,subprocess,numpy as np
from common import *
sys.modules.setdefault('dill',pickle); sys.path.insert(0,C+'dln2020'); from dlnpyutils import utils as dln,coords; from sklearn.cluster import DBSCAN
_x=coords.xmatch   # today's numpy no longer turns a one-element array into a number; the 2020 one did
coords.xmatch=lambda a,b,c,d,dcr=2.,unique=False:_x(a,b,c,d,float(np.asarray(dcr).ravel()[0]) if np.size(dcr)==1 else dcr,unique=unique)
import measure as Z,outcome2 as Q; from predict_base import ST
src=subprocess.run(['git','-C',C+'nsc-src','show','78b3141:python/nsc_instcal_combine_cluster.py'],capture_output=True,text=True,check=True).stdout; cut=lambda n:re.search(rf'^def {n}\(.*?(?=^def )',src,re.S|re.M).group(0)
code='\n'.join(cut(n) for n in('add_elements','seqcluster','meancoords','hybridcluster')); code,NS=re.subn(r"(?m)^(\s+obj\['\w+'\]\[i\] = cat\['\w+'\]\[indx\])[ \t]*$",r'\1[0]',code)   # one-element arrays again: same value, form that today's numpy accepts
L0='labels[bdb] = labels2+np.max(labels)+1'; E0='eps = np.maximum(3*np.median(err),0.3)'; assert code.count(L0)==1 and code.count(E0)==1
def build(line,eps): g=dict(np=np,dln=dln,coords=coords,DBSCAN=DBSCAN,time=time); exec(code.replace(L0,line).replace(E0,eps),g); return g
CH='labels[bdb] = labels2'; raw={'original':build(L0,E0),'changed':build(CH,E0)}; mod={'original':build(L0,'eps = EPS'),'changed':build(CH,'eps = EPS')}
DT=[('EXPOSURE','U60'),('RA',float),('DEC',float),('RAERR',float),('DECERR',float),('ASEMI',float),('BSEMI',float),('THETA',float),('FWHM',float),('MJD',float)]
def table(ex,ra,de,er,ed,mjd): T=np.ones(len(ra),dtype=DT); T['EXPOSURE'],T['RA'],T['DEC'],T['RAERR'],T['DECERR'],T['MJD']=ex,ra,de,er,ed,mjd; return T
def run(g,T,eps=None):
    g['EPS']=eps
    with contextlib.redirect_stdout(io.StringIO()): return np.array(g['hybridcluster'](T.copy())[0]).astype(int)
def rslope(t,x,e):
    with np.errstate(all='ignore'),contextlib.redirect_stdout(io.StringIO()): return dln.robust_slope(t-t.mean(),x-x.mean(),e,reweight=True)
def judge(s,T,I,lab):
    """classes from a set of labels, with the motion fit of the public code (dln.robust_slope)"""
    E=[]; x,y=off(s,T['RA'],T['DEC'])
    for k in set(lab[I]):
        J=np.where(lab==k)[0]; p=(float('nan'),)*4
        if len(J)>1:
            try: a,b=rslope(T['MJD'][J]/365.2425,x[J]*1000,T['RAERR'][J]*1000),rslope(T['MJD'][J]/365.2425,y[J]*1000,T['DECERR'][J]*1000); p=(a[0],b[0],a[1],b[1])
            except Exception: FAIL[0]+=1
        E.append(dict(non=int((lab[I]==k).sum()),ndet=len(J),pmra=float(p[0]),pmdec=float(p[1]),pmraerr=float(p[2]),pmdecerr=float(p[3]),dx=float(x[J].mean()),dy=float(y[J].mean())))
    return Q.judge(s,E,s['pm'])
FAIL=[0]
if __name__=='__main__':
    rng=np.random.default_rng(3); days=np.concatenate([57000+365*y+np.array([0,2,5,9,30,31]) for y in range(5)]).astype(float); print('one-element assignments rewritten for today\'s numpy:',NS); print('1. simulated star, 5 seasons of 6 detections, error 0.04 arcsec, code untouched except the one line; one noise draw')
    for v in(0,.2,.4,.6,1.):
        n=len(days); T=table([f'c{int(d)}' for d in days],150+(v*(days-57388.5)/365.25+rng.normal(0,.04,n))/3600,rng.normal(0,.04,n)/3600,np.full(n,.04),np.full(n,.04),days); print(f"  {v} arcsec/yr: entries original {len(set(run(raw['original'],T)))}, changed {len(set(run(raw['changed'],T)))}")
    n=12; d=57000.+np.arange(n)*30; x=np.r_[rng.normal(0,.04,n-1),.62]; er=np.r_[np.full(n-1,.04),.25]; T=table([f'c{int(q)}' for q in d],150+x/3600,rng.normal(0,.04,n)/3600,er,er,d); a,b=run(raw['original'],T),run(raw['changed'],T); print('  still star with one poor detection 0.62 arcsec off (error 0.25, so within its 3 sigma): labels original',a.tolist(),'changed',b.tolist())
    S=[r for r in csv.DictReader(open('sample2.csv')) if r['stratum']=='main' and r['blend']!='1' and (r['role']=='control' or int(r['bin'])>=3)]; O={r['source_id']:r for r in csv.DictReader(open('outcomes.csv'))}; c=collections.Counter(); ev=collections.Counter(); pa=collections.Counter()
    for r in S:
        i=r['source_id']; s=ST[i]; _,M=Z.load(i)
        if len(M['mjd'])<3: continue
        T=table(M['exposure'],M['ra'],M['dec'],M['raerr'],M['decerr'],M['mjd']); eps=float(r['eps'] or .4); I=ontrack(s,M); lo,lc=run(mod['original'],T,eps),run(mod['changed'],T,eps); moved=np.where(lo!=lc)[0]; new=lc.copy()
        # matched leftovers: changed label is that of a DBSCAN centre, original label is another number
        X=np.array(off(s,M['ra'],M['dec'])).T; K0=[k for k in set(lc) if np.any((lc==k)&(lo==k))]
        for j in moved:
            if lc[j] not in K0: continue
            core=np.where((lc==lc[j])&(lo==lc[j]))[0]; dist=np.hypot(*(X[core]-X[j]).T).min(); maj=collections.Counter(M['id'][core]).most_common(1)[0][0]; same=M['id'][j]==maj; ev['all','joined' if same else 'separate']+=1
            if dist>.6: ev['clear (over 0.6 arcsec from every member)','joined' if same else 'separate']+=1
        if r['role']!='program' or not len(I): continue
        q=O[i]; co,cc=judge(s,T,I,lo),judge(s,T,I,lc); lost=q['any']=='0'; c['stars']+=1; c['lost in catalogue']+=lost; c['partition of the star differs between the two lines']+=len({(a,b) for a,b in zip(lo[I],lc[I])})!=len(set(lc[I])) or len(set(lo[I]))!=len(set(lc[I]))
        for n,k in(('any',1),('largest',2),('nearest',3)): c[f'{n}: lost, original line']+=not co[k]; c[f'{n}: lost, changed line']+=not cc[k]
        c['lost in catalogue and with the original line']+=lost and not co[1]; c['of those, right with the changed line']+=lost and not co[1] and cc[1]; c['right with the original line, lost with the changed']+=co[1] and not cc[1]
        ids=M['id'][I]; f=lambda l:tuple(sorted(collections.Counter(l).values())); P=lambda l:len({(a,b) for a,b in zip(l[I],ids)})==len(set(ids))==len(set(l[I])); pa['original line gives exactly the catalogue partition']+=P(lo); pa['changed line gives exactly the catalogue partition']+=P(lc); pa['stars where the lines differ: original exact']+=P(lo) and not P(lc); pa['stars where the lines differ: changed exact']+=P(lc) and not P(lo)
    print('2. real stars'); [print('  ',k,v) for k,v in c.items()]; print('   motion fits that failed',FAIL[0]); print('3. catalogue against the code'); [print('  ',k,v) for k,v in pa.items()]; [print('   leftover matched to a centre,',k[0]+':',k[1],v) for k,v in sorted(ev.items())]
