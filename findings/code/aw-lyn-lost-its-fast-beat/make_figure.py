"""Draws the figure from aw_lyn_tess.csv and seasons.csv. Run: uv run --with numpy,matplotlib,pillow python make_figure.py out.webp"""
import csv,os,sys,numpy as np,matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
H=os.path.dirname(os.path.abspath(__file__)); rd=lambda n: list(csv.DictReader(open(os.path.join(H,n))))
INK,SOFT,GRID='#191919','#666666','#e6e6e6'; plt.rcParams.update({'font.family':'DejaVu Sans','font.size':10.5,'text.color':INK,'axes.labelcolor':INK,'xtick.color':SOFT,'ytick.color':SOFT,'axes.edgecolor':'#bbbbbb','axes.spines.top':False,'axes.spines.right':False})
def light(sector,P0,P1):   # sky level and slow drift taken out, both beats fitted at the same time
    r=[x for x in rd('aw_lyn_tess.csv') if x['sector']==sector]; t,y,b=[np.array([float(x[k]) for x in r]) for k in ('bjd_minus_2457000','flux_e_per_s','sky_e_per_s_per_pixel')]; k=abs(b-np.median(b))<6*1.48*np.median(abs(b-np.median(b)))+15; t,y,b=t[k],y[k],b[k]; N=[b-b.mean()]
    for q in np.split(np.arange(len(t)),np.flatnonzero(np.diff(t)>.7)+1):
        x=(t[q]-t[q].mean())/max(np.ptp(t[q])/2,.1)
        for p in range(3): c=np.zeros(len(t)); c[q]=x**p; N.append(c)
    f=[1/P1,2/P1,1/P0+1/P1,1/P1-1/P0]+[j/P0 for j in range(1,7)]; W=[h(2*np.pi*v*t) for v in f for h in (np.cos,np.sin)]; A=np.array(N+W).T; g=np.ones(len(t),bool)
    for _ in range(3): q=np.linalg.lstsq(A[g],y[g],rcond=None)[0]; d=y-A@q; g=abs(d)<6*1.48*np.median(abs(d[g]))
    return t[g],(y-np.array(N).T@q[:len(N)])[g]
fig=plt.figure(figsize=(9.6,7.4)); gs=fig.add_gridspec(2,2,height_ratios=[1,1.35],hspace=.42,wspace=.16,left=.1,right=.975,top=.925,bottom=.075)
for i,(s,P,lab) in enumerate((('20',(.46444,.34486),'January 2020: two beats'),('47',(.46487,.34486),'January 2022: one beat'))):
    a=fig.add_subplot(gs[0,i]); t,y=light(s,*P); t0=t[np.flatnonzero(np.diff(t)>.7)[0]+1]; k=(t>=t0)&(t<t0+9); a.plot(t[k]-t0,y[k],'-',color='#257de0',lw=.9,alpha=.55); a.plot(t[k]-t0,y[k],'.',color='#257de0',ms=3.6); a.set_title(lab,loc='left',fontsize=11.5,color=INK,fontweight='bold'); a.set_xlabel('days'); a.set_xlim(-.1,9.1); a.grid(axis='y',color=GRID,lw=.8); a.set_axisbelow(True)
    a.set_ylim(-19,40)
    if i==0: a.set_ylabel('AW Lyn in TESS\n(electrons per second)')
a=fig.add_subplot(gs[1,:]); R=[r for r in rd('seasons.csv') if r['star']=='AW Lyn']
for sv,c,m,z in (('Catalina','#8a8a8a','s',2),('Gaia','#8a8a8a','D',2),('ATLAS','#f47230','o',3),('ZTF','#257de0','o',4),('TESS','#00b894','^',5)):
    r=[x for x in R if x['survey']==sv]; x0,x1,v,e=[np.array([float(q[k]) for q in r]) for k in ('start','end','fast_over_slow','ratio_err')]; x=(x0+x1)/2+({'ATLAS':-.07,'ZTF':.07}.get(sv,0)); a.errorbar(x,v,e,xerr=(x1-x0)/2 if sv in('Catalina','Gaia') else None,fmt=m,color=c,ms=8 if m!='^' else 9.5,mec='white' if sv!='Gaia' else c,mew=1.2 if sv!='Gaia' else 1.6,elinewidth=1.4,zorder=z,label=sv,mfc=c if sv!='Gaia' else 'white')
    if sv=='ATLAS': a.plot(x[-1:],v[-1:],'o',ms=8,mfc='white',mec=c,mew=1.6,zorder=6); a.text(2027.25,.2,'autumn 2026:\nweak limit',fontsize=9,color=SOFT,ha='right',va='bottom')
a.axvspan(2021.453,2021.755,color='#f0e4d6',zorder=0,lw=0); a.text(2021.9,1.42,'fast beat lost between\nJune and October 2021',fontsize=10.5,color=INK,va='center'); a.axhline(0,color='#bbbbbb',lw=1); a.set_ylim(-.09,2.05); a.set_xlim(2004.8,2027.4); a.set_xticks(range(2006,2028,3)); a.grid(axis='y',color=GRID,lw=.8); a.set_axisbelow(True); a.set_ylabel('swing of the fast beat\n(slow beat = 1)'); a.set_title('Fast beat against slow beat, 2005 to 2026',loc='left',fontsize=11.5,fontweight='bold'); a.legend(loc='upper right',ncol=5,frameon=False,handletextpad=.3,columnspacing=1.2,bbox_to_anchor=(1.0,1.13))
out=sys.argv[1]; fig.savefig(out+'.png',dpi=125); from PIL import Image; Image.open(out+'.png').convert('RGB').save(out,'WEBP',quality=86,method=6); os.remove(out+'.png'); print(os.path.getsize(out))
