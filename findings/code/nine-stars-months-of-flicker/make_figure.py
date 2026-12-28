"""Draws the figure of the page from the tables in this folder. Run: uv run --with numpy,pandas,matplotlib,pillow python make_figure.py out.webp"""
import sys,numpy as np,pandas as pd,matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt; from PIL import Image
src=open('measure.py').read(); exec(src[:src.index("R=[]; X={}")])   # same tables, same quiet levels
res=pd.read_csv('results.csv').set_index('star'); GA,RE,GR,INK,MUT='#257de0','#f47230','#00b894','#191919','#666666'
plt.rcParams.update({'font.family':'DejaVu Sans','font.size':12,'axes.edgecolor':'#b8b8b8','axes.linewidth':.8,'xtick.color':MUT,'ytick.color':MUT,'text.color':INK,'axes.labelcolor':MUT})
yr=lambda m:2000+(np.asarray(m,float)-51544.5)/365.25
fig=plt.figure(figsize=(13,13.6),facecolor='white'); gs=fig.add_gridspec(4,6,hspace=.42,wspace=.75,left=.06,right=.985,top=.925,bottom=.05,height_ratios=[1,1,1,1.25])
def gaia(s): a=G[G.star==s]; return a.mjd.values,(a.G[quiet(a.mjd,MID[s])].median()-a.G).values
top=dict(A=.36,B=.17,C=.48,D=.66,E=.40,F=.27,G=.25,H=.13,I=.13)
def base(ax):
    ax.grid(axis='y',color='#ececec',lw=.8); ax.set_axisbelow(True); ax.tick_params(length=0); [ax.spines[k].set_visible(False) for k in ('top','right','left')]
for n,s in enumerate('ABCDEFGHI'):
    ax=fig.add_subplot(gs[n//3,2*(n%3):2*(n%3)+2]); base(ax); hi=top[s]
    if s in 'ABCDEFGH':
        for b,c in (('r',RE),('g',GR)): x=ztf(s,b); ax.plot(yr(x.index),x.values,'.',ms=3.2,color=c,alpha=.55,mew=0,rasterized=True)
    if s in 'HI':
        x=pd.concat([asas(s,'V'),asas(s,'g')]).sort_index(); k=np.floor(x.index.values/10); y=x.groupby(k).mean(); ax.plot(yr(y.index.values*10+5),y.values,'.',ms=4.5,color='#9a9a9a',mew=0)
    t,y=gaia(s); ax.plot(yr(t),y,'o',ms=4,color=GA,mec='white',mew=.4); ax.set_xlim(2014.3,2026); ax.set_ylim(-.28*hi,hi); ax.set_xticks([2015,2017,2019,2021,2023,2025])
    ax.set_title(f"{s}{'' if s in 'ABCD' else ' (weaker)'}   magnitude {S.G[s]:.1f}   {S.teff_gspphot[s]:,} K",loc='left',fontsize=12,color=INK,pad=5)
ax=fig.add_subplot(gs[3,:3]); base(ax)
for b,c in (('r',RE),('g',GR)):
    z=Z[(Z.star=='C')&(Z.band==b)]; m=z[quiet(z.mjd,MID['C'])].groupby('field').mag.median(); i=z.mjd.between(58545,58870); ax.plot(z.mjd[i],(z.field.map(m)-z.mag)[i],'.',ms=6,color=c,alpha=.75,mew=0)
t,y=gaia('C'); i=(t>58545)&(t<58870); ax.plot(t[i],y[i],'o',ms=6.5,color=GA,mec='white',mew=.6); mo=[58574,58635,58696,58758,58819]; ax.set_xticks(mo); ax.set_xticklabels(['Apr 2019','Jun','Aug','Oct','Dec']); ax.set_xlim(58545,58870); ax.set_ylim(-.09,.48); ax.set_title('Star C, close-up of 2019 (every exposure)',loc='left',fontsize=12,color=INK,pad=5); ax.set_ylabel('magnitudes brighter')
ax=fig.add_subplot(gs[3,3:]); base(ax); P0=1.2605
for b,c in (('r',RE),('g',GR)):
    z=Z[(Z.star=='A')&(Z.band==b)&(Z.field==591)]; m=z.mag[quiet(z.mjd,58710)].median(); i=z.mjd.between(58675,58760); ph=((z.mjd[i]-58700)/P0)%1; [ax.plot(ph+k,(m-z.mag[i]),'.',ms=7,color=c,alpha=.8,mew=0) for k in (0,1)]
t,y=gaia('A'); i=(t>58675)&(t<58760); [ax.plot(((t[i]-58700)/P0)%1+k,y[i],'o',ms=6.5,color=GA,mec='white',mew=.6) for k in (0,1)]
T=pd.read_csv('tess_star_A.csv').dropna(subset=['second']); q=np.floor((((T.mjd-58700)/P0)%1)*12); h=T.groupby(q).second.mean(); h=(h-h.min())/(h.max()-h.min())*.12; xx=np.r_[(h.index+.5)/12,(h.index+.5)/12+1]; ax.plot(xx,np.r_[h,h],'-',lw=2,color=INK); ax.annotate('TESS (height not to scale)',(1.95,.0),xytext=(1.99,-.075),ha='right',fontsize=11,color=INK)
ax.set_xlim(0,2); ax.set_xticks([0,.5,1,1.5,2]); ax.set_ylim(-.1,.40); ax.set_xlabel('turns of 1.26 days'); ax.set_title('Star A, July to September 2019, folded on 1.26 days',loc='left',fontsize=12,color=INK,pad=5)
fig.text(.06,.972,'Magnitudes brighter than normal. Up is brighter; the vertical scales differ.',fontsize=13.5,color=INK)
xs=.06
for c,l,w in ((GA,'Gaia visits',.115),(RE,'ZTF red light, one point a night',.27),(GR,'ZTF green light',.145),('#9a9a9a','ASAS-SN, ten-night means (H and I)',.3)): fig.add_artist(plt.Line2D([xs+.005],[.955],marker='o',ms=7,color=c,ls='')); fig.text(xs+.014,.955,l,va='center',fontsize=12,color=MUT); xs+=w
fig.savefig('fig_tmp.png',dpi=100); im=Image.open('fig_tmp.png').convert('RGB'); o=sys.argv[1] if len(sys.argv)>1 else 'figure.webp'
for q in (86,80,74,68,60,50):
    im.save(o,'WEBP',quality=q,method=6)
    import os
    if os.path.getsize(o)<145000: break
os.remove('fig_tmp.png'); print(o,im.size,q,os.path.getsize(o))
