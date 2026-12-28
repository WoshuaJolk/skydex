"""Near-ultraviolet light of the listed giants against similar giants, and what a pair of normal stars would add"""
import numpy as np,pandas as pd,glob
rn,rg,rc=7.24,2.5,1.3
def load(fs):
    d=pd.concat([pd.read_csv(f+'.csv') for f in fs]);n=pd.concat([pd.read_csv(f+'_nuv.csv') for f in fs]);n=n[(n.nuv>0)&(n.fov<.55)&(n.sep<4)&(n.enuv<.25)]
    return d.drop_duplicates('source_id').merge(n.sort_values('enuv').groupby('source_id').first().reset_index(),on='source_id')
G=load(sorted(f[:-4] for f in glob.glob('gb??.csv')));G=G[G.ebv<.08];x=(G.bp_rp-rc*G.ebv).values;y=(G.nuv-rn*G.ebv-G.gm+rg*G.ebv).values;h=G.mh.values
X=lambda x,h:np.c_[np.ones(np.size(x)),x-1.25,(x-1.25)**2,h];k=np.isfinite(y)
for _ in range(8):p=np.linalg.lstsq(X(x,h)[k],y[k],rcond=None)[0];r=y-X(x,h)@p;s=1.4826*np.median(abs(r[k]));k=abs(r)<4*s
print('giants',len(G),'NUV-G = %.2f %+.1f dc %+.1f dc2 %+.2f mh, scatter %.2f'%(*p,s),'residual percentiles 5,16,50,84,95',np.percentile(r,[5,16,50,84,95]).round(2))
D=load(['dwarfs']);m=(D.nuv+5*np.log10(D.parallax/100)).values;B=lambda M,h:np.c_[np.ones(np.size(M)),M-.95,(M-.95)**2,h*np.ones(np.size(M))];a=B(D.mass.values,D.mh.values);kk=D.mass.notna().values
for _ in range(6):q=np.linalg.lstsq(a[kk],m[kk],rcond=None)[0];rr=m-a@q;sd=1.4826*np.median(abs(rr[kk]));kk=D.mass.notna().values&(abs(rr)<4*sd)
S=pd.read_csv('src.csv').set_index('source_id');C=pd.read_csv('../../../../code/gaia-dr4-dark-compact-tier-a-11/catalog_11.csv')
T={1806963939117958912:(22.376,.39,.230),3071653034054312064:(18.550,.017,.020),1589845095951299712:(18.852,.07,.0136),1293959713688877952:(18.62,.02,.0101),5468674518174169984:(20.720,.17,.073),3535717137922819072:(16.999,.02,.064),5051423534905988480:(19.420,.024,.0199),6221337682482337408:(20.458,.235,.0815)}
Mg=np.linspace(.7,1.25,1101)
for sid,(nu,en,sfd) in T.items():
    z=S.loc[sid];px=C.set_index('source_id').parallax_dr4_mas[sid]-z.tentative_parallax_bias
    for nm,E in(('dust map',sfd),('Gaia dust',z.ag/rg)):
        if E is None:continue
        c0=z.bp_rp-rc*E;v=nu-rn*E-z.phot_g_mean_mag+rg*E;ex=v-(X(c0,z.mh)@p)[0];ex0=v-(X(c0,0)@p)[0];sh=np.mean(r[abs(x-c0)<.08]<=ex);Mn=nu-rn*E+5*np.log10(px/100)
        pm=lambda f,hh:2*Mg[abs(B(Mg,hh)@q-2.5*np.log10(2)-(Mn-2.5*np.log10(f))).argmin()]
        mh=np.clip(z.mh,-.5,.4);e=1-10**(.4*ex) if ex<0 else 0
        print('%d G %.2f %s E(B-V) %.3f col %.3f mh %.2f NUV-G0 %.2f, minus expected %.2f (solar metals %.2f), as bright %.3f of %d | M_NUV %.2f: pair with all the light %.2f Suns, pair that explains the excess %s'%(sid,z.phot_g_mean_mag,nm,E,c0,z.mh,v,ex,ex0,sh,(abs(x-c0)<.08).sum(),Mn,pm(1,mh),'%.2f'%pm(e,mh) if e>.1 else '-'))
print('\nChance that the giant plus a pair of normal stars is as faint as measured');g=np.random.default_rng(2)
for sid,ws in((1806963939117958912,(1.77,1.9,2.0,2.1)),(1293959713688877952,(1.6,1.7,1.8)),(3535717137922819072,(1.4,1.45,1.6)),(5468674518174169984,(1.65,1.86,1.95)),(1589845095951299712,(1.6,1.86)),(3071653034054312064,(1.8,2.03,2.2)),(5051423534905988480,(1.7,1.94)),(6221337682482337408,(1.6,2.0))):
    z=S.loc[sid];nu,en,sfd=T[sid];px=C.set_index('source_id').parallax_dr4_mas[sid]-z.tentative_parallax_bias
    for nm,E in(('dust map',sfd),('Gaia dust',z.ag/rg)):
        if E is None:continue
        c0=z.bp_rp-rc*E;hh=np.clip(z.mh,-.5,.4);Go=z.phot_g_mean_mag-rg*E;v=nu-rn*E-Go;MG=Go+5*np.log10(px/100);n=100000;gi=(X(c0,z.mh)@p)[0]+g.choice(r[abs(x-c0)<.1],n)+.1*g.normal(size=n);o=[]
        for w in ws:
            L=sum(10**(-.4*((B(w/2,hh)@q)[0]+sd*g.normal(size=n)-MG)) for _ in(0,1));t=-2.5*np.log10(10**(-.4*gi)+L)+en*g.normal(size=n);o.append('%.2f: %.3f'%(w,(t>=v).mean()))
        print(sid,nm,'giant alone %.3f |'%((gi+en*g.normal(size=n))>=v).mean(),'pair of '+', '.join(o))
print('dwarf scatter %.2f, masses %.2f to %.2f'%(sd,D.mass.min(),D.mass.max()))
print('\nThe dwarf 5413423616507348864');z=S.loc[5413423616507348864];px=1.5221+.0635
for nm,nu,E in(('entry limit',22.2,z.ag/rg),('GALEX, Gaia dust',20.241,z.ag/rg),('GALEX, dust map',20.241,.2299)):
    Mn=nu-rn*E+5*np.log10(px/100);e=[(B(m1,0.)@q)[0] for m1 in(.80,.85,.94)]
    print(nm,'E(B-V) %.2f, absolute NUV %.2f; expected for one dwarf of 0.80, 0.85, 0.94 Suns %s; absolute G %.2f colour %.3f'%(E,Mn,np.round(e,2),z.phot_g_mean_mag-rg*E+5*np.log10(px/100),z.bp_rp-rc*E),'; all light from one star %.2f or a pair of %.2f'%(Mg[abs(B(Mg,0.)@q-Mn).argmin()],2*Mg[abs(B(Mg,0.)@q-2.5*np.log10(2)-Mn).argmin()]))
d=D.assign(m=m);cd=D.bp_rp-rc*D.ebv;w=abs(cd-(z.bp_rp-rc*z.ag/rg))<.04;print('dwarfs of the same colour:',w.sum(),'NUV-G median %.2f, 5-95%% %s; this star %.2f'%(np.median((D.nuv-D.gm)[w]),np.percentile((D.nuv-D.gm)[w],[5,95]).round(2),20.241-14.355-(rn-rg)*z.ag/rg))
import json
P=[]
for sid,(nu,en,sfd) in T.items():
    z=S.loc[sid];E=z.ag/rg;P.append([str(sid)[:4],round(z.bp_rp-rc*E,3),round(nu-rn*E-z.phot_g_mean_mag+rg*E,2)])
i=np.random.default_rng(4).permutation(len(G))[:250];cc=np.linspace(1.,1.42,15)
json.dump(dict(giants=[[round(float(x[j]),3),round(float(y[j]),2)] for j in i],line=[[round(float(c),3),round(float((X(c,0.)@p)[0]),2)] for c in cc],targets=P),open('plot.json','w'))
