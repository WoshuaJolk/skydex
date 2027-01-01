"""Does the ground data alone, without any Gaia epoch astrometry of this star, show a curved path?"""
from fitall import *
def gonly(parts):
    G=raw_gaia();D=joint(G,parts);n=len(G);return Data(*[x[n:] for x in(D.t,D.ce,D.cn,D.pf,D.y,D.sig,D.L)],D.wid,np.zeros(len(D.y)-n,bool))
Z=pub_ground(('ztf',))
for lab,p in(('PS1+VISTA+DECam',[new()]),('with ZTF',[new(),Z]),('VISTA+DECam',[new(['vista','dec'])])):
    D=gonly(p);r=table(D,lab);print(lab,{k:(round(v,2) if isinstance(v,float) else v) for k,v in r.items() if k!='data'})
T=pd.read_csv('target_epochs.csv');print('largest pulls from the joint orbit:');D=joint(raw_gaia(),[new()]);c,P,e,tp=best_orbit(D);_,q=lsq(D,xorb(D,P,e,tp));X=np.column_stack([D.L,D.pf,xorb(D,P,e,tp)]);z=(D.y-X@q)/D.sig;n=len(raw_gaia());m=len(T);print('orbit P e tp',round(P,2),round(e,3),round(tp+2017.5,2),'chi2 Gaia',(z[:n]**2).sum().round(1),'E',(z[n:n+m]**2).sum().round(1),'N',(z[n+m:]**2).sum().round(1));print(pd.DataFrame(dict(grp=T.grp,E=z[n:n+m].round(1),N=z[n+m:].round(1))).T.to_string(header=False))
