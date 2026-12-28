import sys; sys.path.insert(0,'.')
from model import *
import pickle
df,d=load('sample'); X,V=cat(d); Y,YV=d['Ha'],d['Ha_v']; n=len(df)
MG=df.PHOT_G_MEAN_MAG+5*np.log10(np.clip(df.PARALLAX,1e-3,None)/100); wd=((df.PARALLAX/df.PARALLAX_ERROR>5)&(MG>7))|(df.LOGG>=5.5)
grp=np.where(wd,'WD',np.where(df.LOGG<3.6,'HB',np.where((df.LOGG>=3.75)&(df.LOGG<5.25),'BS','other'))); star=grp!='WD'
fold=np.random.default_rng(1).integers(0,10,n); out=np.zeros(n,bool)
for it in range(4):
    hi=star&~out&(df.SN_R>40).values&(df.SN_B>35).values; good=star&~out&(df.SN_R>15).values
    M=Pred(X,V,Y,YV,good,hi,fold,K=20); P=M.pred(M.Z,fold); S={}
    for sg in (1.5,3.):
        b,e,ch=core(Y,YV,P,dil=False,sig=sg); m,s=local_sigma(df,b[:,-1],star); S[sg]=((b[:,-1]-m)/np.maximum(s,e[:,-1]),(b[:,-1]-m)*sg*2.5066,ch)
    out=(abs(S[1.5][0])>4)|(abs(S[3.][0])>4); print(it,[(sg,g,(grp==g).sum(),((grp==g)&(S[sg][0]>5)).sum(),((grp==g)&(S[sg][0]<-5)).sum(),((grp==g)&(S[sg][0]>4)).sum(),((grp==g)&(S[sg][0]<-4)).sum()) for sg in S for g in ('BS','HB')],flush=True)
pickle.dump(dict(P=P,S=S,fold=fold,grp=grp,df=df,M=M),open('data/m3.pkl','wb'))
import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
for g in ('BS','HB'):
    s=np.maximum(S[1.5][0],S[3.][0]); I=np.where(grp==g)[0]; I=I[np.argsort(-s[I])][:60]; f,a=plt.subplots(6,10,figsize=(26,15))
    for x,i in zip(a.flat,I):
        x.plot(oa,P[i],'k-',lw=.8); x.plot(oa,Y[i],'r-',lw=.8); x.plot(oa,Y[i]-P[i]+.3,'b-',lw=.7); x.axhline(.3,lw=.3); x.set_title('T%d g%.1f SN%d s%.1f/%.1f v%d'%(df.TEFF[i],df.LOGG[i],df.SN_R[i],S[1.5][0][i],S[3.][0][i],df.VRAD[i]),fontsize=7); x.set_ylim(0,1.3)
    plt.tight_layout(); plt.savefig(f'tmp/top_{g}.png',dpi=65)
    I=np.where(grp==g)[0]; I=I[np.argsort(s[I])][:20]; print(g,'most negative',[(int(df.TEFF[i]),round(float(df.LOGG[i]),1),int(df.SN_R[i]),round(float(S[1.5][0][i]),1),round(float(S[3.][0][i]),1)) for i in I])
