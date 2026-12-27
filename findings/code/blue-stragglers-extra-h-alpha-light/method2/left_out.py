"""The blind method (blind1/s5b_real.py) on the stars its sample left out (Redrock class not STAR). Model, scatter calibration, quality cut and thresholds stay those of the blind run: the new stars never enter them."""
src=open('s5b_real.py').read()
a="Y,YV=d['Ha'],d['Ha_v']; star=grp!='WD'"; assert a in src
src=src.replace(a,"""
xf,xd=load('ext'); MG=xf.PHOT_G_MEAN_MAG+5*np.log10(np.clip(xf.PARALLAX,1e-3,None)/100); wd=((xf.PARALLAX/xf.PARALLAX_ERROR>5)&(MG>7))|(xf.LOGG>=5.5)
xg=np.where(wd,'WD',np.where(xf.LOGG<3.6,'HB',np.where((xf.LOGG>=3.75)&(xf.LOGG<5.25),'BS','other'))); xX,xV=cat(xd); xZ=M.lat(xX,xV); xo=np.random.default_rng(1).integers(0,10,len(xf)); xP=M.pred(xZ,xo)
df=pd.concat([df.assign(ext=False),xf.assign(ext=True)],ignore_index=True); d={k:np.concatenate([d[k],xd[k]]) for k in d}; grp=np.concatenate([grp,xg]); fold=np.concatenate([fold,xo]); P=np.concatenate([P,xP]); M.Z=np.concatenate([M.Z,xZ]); n=len(df); new=df.ext.values; print('new stars measured',{g:int((xg==g).sum()) for g in set(xg)})
Y,YV=d['Ha'],d['Ha_v']; star=(grp!='WD')&~new""")
src=src.replace("data/final.parquet","data/final_ext.parquet"); src=src[:src.index("for g in ('BS','HB'):\n    m=grp==g; N=m.sum()")]
exec(src)
o=pd.read_parquet('../../blind1/data/final.parquet').set_index('TARGETID'); q=df[~df.ext].set_index('TARGETID'); print('old stars unchanged:',int((q.final==o.final.reindex(q.index)).sum()),'of',len(q),'max score difference %.2g'%np.nanmax(np.abs(q.s1-o.s1.reindex(q.index))))
df['v']=df.PHOT_VARIABLE_FLAG.astype(str)=='VARIABLE'; df['p1']=(df.s1>5)&(df.EW>.1)&df.qual; df['ng']=(df.neg<-5)&df.qual
from math import lgamma,exp
def fisher(a,b,c,e):
    n=a+b+c+e; r=a+b; k=a+c; L=lambda x:lgamma(r+1)-lgamma(x+1)-lgamma(r-x+1)+lgamma(n-r+1)-lgamma(k-x+1)-lgamma(n-r-k+x+1)-lgamma(n+1)+lgamma(k+1)+lgamma(n-k+1); p0=L(a); return sum(exp(L(x)) for x in range(max(0,k-(n-r)),min(r,k)+1) if L(x)<=p0+1e-9)
f=lambda k,n:'%d of %d = %.2f%%'%(k,n,100*k/max(n,1))
for lab,m in (('blind sample',~df.ext),('left out',df.ext),('together',df.ext|True)):
    for lv,w in (('all',df.v|True),('no Gaia variables',~df.v)):
        B=df[m&w&df.qual&(df.group=='BS')]; H=df[m&w&df.qual&(df.group=='HB')]
        for c in ('p1','final'): print(lab,'|',lv,'|',{'p1':'core light > 5 sigma','final':'and no companion explains it'}[c],'| BS',f(B[c].sum(),len(B)),'| HB',f(H[c].sum(),len(H)),'| p %.1e'%fisher(B[c].sum(),len(B)-B[c].sum(),H[c].sum(),len(H)-H[c].sum()),'| negative',B.ng.sum(),H.ng.sum())
df.drop(columns=[c for c in df if df[c].dtype==object and c not in('group','SURVEY','PROGRAM','RR_SPECTYPE','PHOT_VARIABLE_FLAG')]).to_parquet('data/final_ext.parquet')
