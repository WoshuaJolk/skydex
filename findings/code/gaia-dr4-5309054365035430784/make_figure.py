"""draws figure.webp from the tables in this folder and results.json (run eclipse.py first)
usage: uv run --with numpy,pandas,matplotlib,pillow python make_figure.py figure.webp"""
import sys,json,numpy as np,pandas as pd,matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
C=json.load(open('config.json')); R=json.load(open('results.json')); BL,OR,INK,GR='#257de0','#f47230','#191919','#666666'
plt.rcParams.update({'font.size':10.5,'axes.edgecolor':'#bbbbbb','axes.labelcolor':GR,'xtick.color':GR,'ytick.color':GR,'text.color':INK,'axes.spines.top':False,'axes.spines.right':False,'font.family':'DejaVu Sans'})
L=pd.read_csv('lightcurve.csv')
def nights(d): d=d[d.groupby('group').mag.transform('size')>=20]; d=d.assign(r=d.mag-d.groupby('group').mag.transform('median'),n=np.floor(d.mjd+.1)); g=d.groupby('n'); return g.mjd.mean().values,g.r.median().values
S={k:nights(d) for k,d in L.groupby('series')}; h=C['half_window']; a,b=C['side_nights']
def depth(t,m,c):
    d=t-c; i=abs(d)<=h; l=(d<-a)&(d>-b); r=(d>a)&(d<b)
    if min(i.sum(),l.sum(),r.sum())<5: return np.nan
    return np.median(m[i]-np.interp(d[i],[np.median(d[l]),np.median(d[r])],[np.median(m[l]),np.median(m[r])]))
AQ='#00b894'; yr=lambda x:2000+(np.asarray(x)-51544.5)/365.25; T=R['fit_full_width_at_half_depth_d'][0]/2; mids=[x for x,_ in R['fit_middles_mjd']]; P=R['period_from_eclipses_d'][0]; t0=mids[2]
fig=plt.figure(figsize=(9.6,7.4),dpi=130); G=fig.add_gridspec(2,1,hspace=.36,left=.085,right=.985,top=.90,bottom=.085); ax=fig.add_subplot(G[0]); hl=[]
g=pd.read_csv('gaia.csv'); d=(g.mjd-t0+P/2)%P-P/2; i=abs(d)<118; q=ax.plot(d[i],1000*(g.bp[i]-g.bp[i&(abs(d)>T+3)].median()),'D',color=AQ,ms=7,mec='white',mew=.8,zorder=5)[0]
for k,col,mk,ms in (('ASAS-SN g',BL,'s',4.5),('ASAS-SN V',OR,'o',5.5)):
    t,m=S[k]
    for c in mids+[mids[-1]+P]:
        i=abs(t-c)<118; o=i&(abs(t-c)>T+4)
        if i.sum()<5: continue
        p=ax.plot(t[i]-c,1000*(m[i]-np.median(m[o])),mk,color=col,ms=ms,mec='white',mew=.6,zorder=3)[0]
    hl.append(p)
ax.set_xlim(-118,118); ax.set_ylim(335,-70); ax.set_xlabel('days from the middle of each eclipse'); ax.set_ylabel('fainter by (thousandths of a mag)'); ax.grid(axis='y',color='#eeeeee',lw=.8); ax.set_axisbelow(True)
fig.legend(hl+[q],['ASAS-SN green: 2019, 2021, 2024, 2026','ASAS-SN yellow-green (V): 2017','Gaia blue: 2014, 2017, 2019'],frameon=False,loc='upper left',bbox_to_anchor=(.075,.938),ncol=3,fontsize=9.5,handletextpad=.2,columnspacing=1.4)
ax=fig.add_subplot(G[1])
for k,col,mk in (('ASAS-SN g',BL,'s'),('ASAS-SN V',OR,'o')): t,m=S[k]; ax.plot(yr(t),1000*(m-np.median(m)),mk,color=col,ms=3,mew=0,zorder=3)
near=R['orbit_dates_giant_nearest'][1:]
for x in near: ax.axvline(yr(x),color=INK,lw=1.2,ls=(0,(4,3)),zorder=1)
for x in R['orbit_dates_partner_nearest']: ax.axvline(yr(x),color='#999999',lw=1.2,ls=(0,(1,2)),zorder=1)
ax.set_ylim(350,-150); ax.set_yticks([-100,0,100,200,300]); ax.set_xlim(2016,2027.4); ax.grid(axis='y',color='#eeeeee',lw=.8); ax.set_axisbelow(True); ax.set_ylabel('fainter by (thousandths of a mag)'); ax.set_xlabel('year   (dashed lines: partner behind the giant; dotted lines: partner in front)')
for x,z in zip(near,('2017','2019','2021','2024','2026')): ax.annotate(z,(yr(x),-145),xytext=(4,0),textcoords='offset points',fontsize=9,color=INK,va='top')
fig.text(.085,.965,'The red giant hides a shining partner every 856 days',fontsize=13.5,weight='bold',va='center')
fig.savefig(sys.argv[1],pil_kwargs=dict(quality=86,method=6) if sys.argv[1].endswith('webp') else {})
