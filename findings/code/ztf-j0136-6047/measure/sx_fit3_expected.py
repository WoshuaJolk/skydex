"""Expected fluxes (micro-Jansky) from 0.75 to 5 micron for every Gaia star of the field, from Gaia BP-RP colour relations measured on clean field stars."""
import numpy as np,pandas as pd,sys,io
B=sys.argv[1] if len(sys.argv)>1 and sys.argv[1].startswith('/') else B
RA,DE=24.165247,60.799107; cd=np.cos(np.radians(DE))
def tsv(f):
    L=[l for l in open(f) if not l.startswith('#') and l.strip()]; d=pd.read_csv(io.StringIO(''.join(L)),sep='\t',dtype=str).iloc[2:].reset_index(drop=True)
    d['Source']=d.Source.str.strip() if 'Source' in d else None
    for c in d.columns:
        if c not in('Source','objID','f_objID'): d[c]=pd.to_numeric(d[c],errors='coerce')
    return d
G=tsv(B+'/data/gaia.tsv'); G['a']=(G.RA_ICRS-RA)*cd*3600; G['d']=(G.DE_ICRS-DE)*3600; G['r']=np.hypot(G.a,G.d); G[['pmRA','pmDE']]=G[['pmRA','pmDE']].fillna(0)
def cat(f,cols):
    d=pd.read_csv(B+'/data/'+f).copy(); d['a']=(d.ra-RA)*cd*3600; d['d']=(d.dec-DE)*3600; return d[['a','d']+cols]
T=cat('i2mass.csv',['j_m','j_msigcom','h_m','h_msigcom','k_m','k_msigcom','ph_qual','cc_flg']); C=cat('icatwise.csv',['w1mpro','w1sigmpro','w2mpro','w2sigmpro'])
def match(X,rad):
    i=[];s=[]
    for a,d in zip(G.a,G.d): q=np.hypot(X.a-a,X.d-d).values; k=q.argmin(); i.append(k); s.append(q[k])
    s=np.array(s); Y=X.iloc[i].reset_index(drop=True).drop(columns=['a','d']); Y[s>rad]=np.nan; return Y
G=pd.concat([G,match(T,1.2),match(C,1.5)],axis=1)
br=G[G.Source=='509914602045552768'].iloc[0]; G['rb']=np.hypot(G.a-br.a,G.d-br.d); G['col']=G.BPmag-G.RPmag
# isolation: no star brighter than G+1.5 inside 6 arcsec
iso=[not ((np.hypot(G.a-a,G.d-d)<7)&(np.hypot(G.a-a,G.d-d)>0.01)&(G.Gmag<g+1.5)).any() for a,d,g in zip(G.a,G.d,G.Gmag)]; G['iso']=iso
Q=dict(J=('j_m','j_msigcom',1594.,1.235),H=('h_m','h_msigcom',1024.,1.662),K=('k_m','k_msigcom',666.7,2.159),W1=('w1mpro','w1sigmpro',309.54,3.353),W2=('w2mpro','w2sigmpro',171.79,4.603))
Z=dict(BP=('BPmag',3552.01,.511),G=('Gmag',3228.75,.622),RP=('RPmag',2554.95,.777))
rel={}
for b,(m,e,z,l) in Q.items():
    s=G[G.iso&(G.rb>50)&(G[e]<.08)&G.col.between(.8,2.2)&(G.Gmag<18.5)]; y=s.RPmag-s[m]; x=s.col-1.3; k=np.ones(len(s),bool)
    for _ in range(5): p=np.polyfit(x[k],y[k],1); q=y-np.polyval(p,x); sd=1.4826*np.median(abs(q[k])); k=(abs(q)<3*max(sd,.03)).values
    rel[b]=(p,sd,int(k.sum()))
if __name__=='__main__':
    for b,v in rel.items(): print(b,'RP-m at BP-RP 1.3 = %.3f, slope %.3f, scatter %.3f, n %d'%(v[0][1],v[0][0],v[1],v[2]))
def pred(rp,col):
    """log10 flux nodes (uJy) at RP,J,H,K,W1,W2"""
    lam=[.777]; f=[np.log10(2554.95e6)-.4*rp]
    for b,(m,e,z,l) in Q.items(): lam.append(l); f.append(np.log10(z*1e6)-.4*(rp-np.polyval(rel[b][0],col-1.3)))
    return np.array(lam),np.array(f)
from scipy.interpolate import PchipInterpolator
def flux(lam,rp,col,measured=None):
    l,f=pred(rp,col); return 10**PchipInterpolator(np.log10(l),f,extrapolate=True)(np.log10(lam))
if __name__=='__main__':
    t=G[G.r<.5].iloc[0]; print('target BP,G,RP',t.BPmag,t.Gmag,t.RPmag,'2MASS',t.j_m,t.h_m,t.k_m)
    l,f=pred(t.RPmag,t.col); print('pred mags', {b:round(t.RPmag-np.polyval(rel[b][0],t.col-1.3),3) for b in Q}); print('nodes',dict(zip(l,(10**f).round(1))))
    print('PS1 uJy',{b:round(10**(-.4*(m-23.9)),1) for b,m in dict(g=18.5141,r=17.7565,i=17.3877,z=17.1740,y=16.9574).items()})
    print('Gaia uJy',{b:round(z*1e6*10**(-.4*t[m]),1) for b,(m,z,ll) in Z.items()}); print('2MASS uJy',{b:round(Q[b][2]*1e6*10**(-.4*t[Q[b][0]]),1) for b in 'JHK'})
    m=G[(np.hypot(G.a-44.36,G.d-14.85)<.5)].iloc[0]; print('mirror star',m.Gmag,m.col,m.j_m,m.h_m,{b:round(m.RPmag-np.polyval(rel[b][0],m.col-1.3),3) for b in Q})
