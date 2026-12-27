"""Draws figure.webp. usage: python make_figure.py OUT.webp   (numpy, pandas, matplotlib, pillow)"""
import sys,io,contextlib,numpy as np,matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
with contextlib.redirect_stdout(io.StringIO()): exec(open('check.py').read().replace('NB=10000','NB=50'))
BL,OR,INK,SOFT='#257de0','#f47230','#191919','#666666'; plt.rcParams.update({'font.family':'DejaVu Sans','font.size':12,'text.color':INK,'axes.edgecolor':'#bbbbbb','axes.labelcolor':SOFT,'xtick.color':SOFT,'ytick.color':SOFT,'axes.spines.top':False,'axes.spines.right':False})
fig,(a,b)=plt.subplots(2,1,figsize=(9,10.4),gridspec_kw=dict(height_ratios=[1,1.35],hspace=.36),facecolor='white')
v=V[(V.band=='G')&V.planet.isin(P.index[OK['G']&(P.group=='tess')])&(V['pub']>0)].copy(); v=v[v.loss<.2]; D=v.planet.map(P.depth); v['x']=v.hours_from_middle/(v.planet.map(P.T14_h)/2); v['w']=(D/v.error)**2; v['y']=v.loss/D; v['p']=v['pub']/D; v['q']=v.tglc/D
v['w']=v.w*np.minimum(1,3*v.error/np.maximum(abs(v.loss-v['pub']),1e-9))                                              # visits over 3 sigma count less, as in check.py
e=np.linspace(-1,1,10); X=[];Y=[];E=[];rg=np.random.default_rng(4); xs=np.linspace(-1.35,1.35,301); W=(v.groupby('planet').w.sum()); W/=W.sum()
for i in range(9):
    g=v[(v.x>=e[i])&(v.x<e[i+1])]; X.append((g.w*g.x).sum()/g.w.sum()); G=[(k.w.sum(),(k.w*k.y).sum()) for _,k in g.groupby('planet')]; G=np.array(G); Y.append(G[:,1].sum()/G[:,0].sum()); j=rg.integers(0,len(G),(4000,len(G))); E.append((G[j,1].sum(1)/G[j,0].sum(1)).std())
for col,c,z in (('rp_published',BL,3),('rp_tglc',OR,2)):
    m=sum(W[n]*loss(separation(xs*P.T14_h[n]/2,P.b[n],P.T14_h[n],P.rp_published[n]),P[col][n],P.u1_G[n],P.u2_G[n])/P.depth[n] for n in W.index); a.plot(xs,-m,color=c,lw=2.2,zorder=z)
    print(col,'curve at the middle',-m[150])
a.errorbar(X,-np.array(Y),yerr=E,fmt='o',color=INK,ms=8,mec='white',mew=1.5,elinewidth=1.6,zorder=5)
a.text(1.02,-.94,'published sizes',ha='left',va='center',fontsize=12); a.plot([.9,.99],[-.94]*2,color=BL,lw=2.6); a.text(1.02,-1.08,'TGLC sizes',ha='left',va='center',fontsize=12); a.plot([.9,.99],[-1.08]*2,color=OR,lw=2.6)
a.set(xlim=(-1.35,1.5),ylim=(-1.2,.08),xlabel='Time from mid-transit, in half transit lengths',ylabel='Brightness change\n(published depth = 1)'); a.set_title(f"Gaia: transits of {main['n']} TESS planets, added up (black)",loc='left',fontsize=14,color=INK,pad=10)
q=S[(S.nb<.01)&~S.at_cutout_edge&(S.raw>0)&(S.raw_err<.05*S.raw)]; o=[]
for n,g in q.groupby('planet'): o.append((n,(g.raw/g.raw_err**2).sum()/(g.raw_err**-2.).sum(),(g.raw_err**-2.).sum()**-.5,(g.tglc/g.tglc_err**2).sum()/(g.tglc_err**-2.).sum(),(g.tglc_err**-2.).sum()**-.5))
o=sorted(o,key=lambda r:r[3]/r[1]); y=np.arange(len(o)); b.axvline(1,color='#999999',lw=1,zorder=0)
b.hlines(y,[r[1] for r in o],[r[3] for r in o],color='#dddddd',lw=2,zorder=1)
for k,c,l in ((1,BL,'raw TESS pixels'),(3,OR,'TGLC light curve')): b.errorbar([r[k] for r in o],y,xerr=[r[k+1] for r in o],fmt='o',color=c,ms=8.5,mec='white',mew=1.3,elinewidth=1.4,zorder=3,label=l)
b.set_yticks(y,[r[0] for r in o],fontsize=10.5,color=INK); b.tick_params(axis='y',length=0); b.set(ylim=(-.8,len(o)-.2),xlabel='Transit depth, divided by the published depth'); b.set_title(f'TESS: {len(o)} planets on stars with almost no neighbour light',loc='left',fontsize=14,color=INK,pad=10); b.legend(frameon=False,loc='lower right',fontsize=12,handletextpad=.3)
fig.savefig('/dev/stdout' if False else sys.argv[1].replace('.webp','.png'),dpi=125,bbox_inches='tight'); from PIL import Image; Image.open(sys.argv[1].replace('.webp','.png')).convert('RGB').save(sys.argv[1],quality=86); print(np.round(X,2),np.round(Y,3),np.round(E,3))
