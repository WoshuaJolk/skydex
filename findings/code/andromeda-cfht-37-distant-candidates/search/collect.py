"""collect.py : gather links from all finished fields, choose S/N cut from the mirrored control only, list survivors, completeness"""
import sys,glob,pickle,os; sys.path.insert(0,'src'); import numpy as np,pandas as pd
def load(ex=('NB_31','TB_84')):
    A=[];C=[];nf=0; T=set()
    for f in glob.glob('data/cfht/lnk/*.pkl'):
        ps=os.path.basename(f)[:-4]
        if ps in ex or ps.startswith('hl'): continue
        r=pickle.load(open(f,'rb')); nf+=1
        for sg,O in ((1,A),(-1,C)):
            for l in r[sg][2]:
                if l['syn']==(-1,-1): O.append(dict(l,ps=ps))
                elif sg==1 and l['syn'][0]==l['syn'][1]>=0: T.add(l['syn'][0])
    return A,C,T,nf
def ded(L):
    L=sorted(L,key=lambda l:-l['minsnr']); used=set(); o=[]
    for l in L:
        k={(int(a),round(float(b),4),round(float(c),4)) for a,b,c in l['det'][['obs','ra','dec']].values}
        if len(k&used)>=2: continue
        used|=k; o.append(l)
    return o
def colour(l):
    m={}; 
    for b,x in zip(l['bands'],l['mags']): m.setdefault(b[0],[]).append(float(x))
    if any(len(v)==2 and abs(v[0]-v[1])>.6 for v in m.values()): return False
    q={k:np.mean(v) for k,v in m.items()}
    if 'g' in q and 'i' in q and not .2<q['g']-q['i']<2.3: return False
    if 'g' in q and 'r' in q and not 0<q['g']-q['r']<1.5: return False
    return True
def cut(C,cls,n=1):
    s=[l['minsnr'] for l in ded(C) if colour(l) and l['cls']==cls]
    for c in range(5 if cls=='3+3' else 7,90):
        if sum(x>=c for x in s)<=n: return c
if __name__=='__main__':
    A,C,T,nf=load(); c={k:cut(C,k) for k in ('3+3','3+2')}; print('fields',nf,'| synthetics linked',len(T),'| control links:',{k:sorted([round(float(l['minsnr']),1) for l in ded(C) if colour(l) and l['cls']==k])[::-1][:12] for k in c},'| S/N cut from control:',c)
    if '--open' in sys.argv:
        for k,l in enumerate(x for x in ded(A) if colour(x) and x['minsnr']>=c[x['cls']]): print(k,l['ps'],l['cls'],'S/N',round(float(l['minsnr']),1),'chi2',round(float(l['chi2']),2),'r',round(float(l['r'])),'+-',round(float(l['sr'])),'mags',np.round(np.array(l['mags'],float),2),l['bands'],'RA',round(float(l['ra']),4),'Dec',round(float(l['dec']),4),'dt',round(float(l['dt']),1))
