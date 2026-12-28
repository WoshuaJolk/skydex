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
fig=plt.figure(figsize=(9.6,7.4),dpi=130); G=fig.add_gridspec(2,2,hspace=.42,wspace=.1,left=.085,right=.985,top=.915,bottom=.085)
ser=[('ZTF g',OR,'o'),('ASAS-SN g',BL,'s')]; T=R['fit_full_width_at_half_depth_d'][0]/2; dep={(k,c):v for k,c,v,_ in R['fit_depths_mmag']}
for j,(c0,(mid,_),gd,lab) in enumerate(zip(C['eclipses'],R['fit_middles_mjd'],[58993.4,60937.1],['May 2020','September 2025'])):
    ax=fig.add_subplot(G[0,j]); 
    for k,col,mk in ser:
        t,m=S[k]; i=abs(t-mid)<62; o=i&(abs(t-mid)>T+3); z=np.median(m[o]); ax.plot(t[i]-mid,1000*(m[i]-z),mk,color=col,ms=5.5,mec='white',mew=.8,label=k+(' (blended with neighbours)' if k[0]=='A' else ''),zorder=3); x=[-62,-T-2,-T+2,T-2,T+2,62]; y=dep[(k,c0)]; ax.plot(x,[0,0,y,y,0,0],color=col,lw=2,alpha=.55,zorder=2)
    ax.axvline(gd-mid,color=INK,lw=1.2,ls=(0,(4,3)),zorder=1); ax.set_xlim(-62,62); ax.set_ylim(135,-60); ax.set_xlabel(f'days from the middle, {lab}'); ax.grid(axis='y',color='#eeeeee',lw=.8); ax.set_axisbelow(True)
    if j==0: ax.set_ylabel('fainter by (thousandths of a mag)'); hl=ax.get_legend_handles_labels(); ax.text(gd-mid-2,-56,"date from\nGaia's orbit",ha='right',va='top',fontsize=9,color=GR)
    else: ax.set_yticklabels([])
ax=fig.add_subplot(G[1,:]); yr=lambda x:2000+(np.asarray(x)-51544.5)/365.25
for k,col,mk in ser:
    t,m=S[k]; X=np.arange(t.min()+15,t.max()-15,2.); v=np.array([1000*depth(t,m,x) for x in X]); ax.plot(yr(X),v,mk,color=col,ms=2.8,mew=0,zorder=3,label=k)
for x in R['orbit_dates_giant_nearest'][2:]: ax.axvline(yr(x),color=INK,lw=1.2,ls=(0,(4,3)),zorder=1)
for x in R['orbit_dates_partner_nearest'][1:]: ax.axvline(yr(x),color='#bbbbbb',lw=1.2,ls=(0,(1,2)),zorder=1)
ax.set_ylim(95,-78); ax.set_yticks([-40,-20,0,20,40,60,80]); ax.set_xlim(2018.1,2026.95); ax.grid(axis='y',color='#eeeeee',lw=.8); ax.set_axisbelow(True); ax.set_ylabel('20-day window fainter than\nthe weeks around it (0.001 mag)'); ax.set_xlabel('year   (dashed lines: partner behind the giant; dotted lines: partner in front)')
for x,z in ((58993.4,'2020'),(59965.2,'2023: too few nights'),(60937.1,'2025')): ax.annotate(z,(yr(x),-76),xytext=(4,0),textcoords='offset points',fontsize=9,color=INK,va='top')
fig.legend(*hl,frameon=False,loc='upper right',bbox_to_anchor=(.99,.962),ncol=2,fontsize=9.5,handletextpad=.2,columnspacing=1.2)
fig.text(.085,.965,'The red giant faded in 2020 and 2025, when its partner was behind it',fontsize=13.5,weight='bold',va='center'); fig.text(.085,.937,'Top: one point a night. Bottom: the same test at every date.',fontsize=10,color=GR,va='center')
fig.savefig('/tmp/f.png' if len(sys.argv)<2 else sys.argv[1],pil_kwargs=dict(quality=86,method=6) if sys.argv[1].endswith('webp') else {})
