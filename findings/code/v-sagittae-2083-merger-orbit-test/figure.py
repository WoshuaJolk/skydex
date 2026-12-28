# draws the picture on the page: how early the eclipses come compared with a steady spiral, and what a 2083 merger predicts next
import os,io,contextlib,runpy,numpy as np,matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt; from matplotlib.lines import Line2D; from PIL import Image
H0=os.path.dirname(os.path.abspath(__file__))
with contextlib.redirect_stdout(io.StringIO()): v=runpy.run_path(H0+'/v_sge_2083.py')
fit,G,b,u83,T0,P0,yr,T=(v[k] for k in ('fit','G','b','u83','T0','P0','yr','T'))
INK,GREY,BLUE='#191919','#666666','#257de0'; plt.rcParams.update({'font.family':['Helvetica Neue','Arial','DejaVu Sans'],'font.size':15})
p0,p8=fit(b,0)[1],fit(b,u83)[1]; h=lambda E,u,p:p[0]+p[1]*E*1e-6+p[2]*G(E,u); y=np.linspace(1962.4,2040,400); E=((y-2000)*365.25+2451545-T0)/P0; d=(h(E,u83,p8)-h(E,0,p0))*1440
fig,ax=plt.subplots(figsize=(11.5,6.6),dpi=125); fig.patch.set_facecolor('white'); now=2026.99
ax.axhline(0,color='#a9a9a9',lw=2.4,zorder=2); k=y<=now; ax.plot(y[k],d[k],color=BLUE,lw=3,zorder=3); ax.plot(y[~k],d[~k],color=BLUE,lw=3,ls=(0,(2.2,1.6)),zorder=3)
r=(b.r-h(b.E.values,0,p0))*1440; e=b.s*1440; tess=b.E.isin(T.E).values
for m,c,f in ((~tess,INK,'white'),(tess,INK,INK)): ax.errorbar(b.yr[m],r[m],e[m],fmt='o',ms=8,mfc=f,mec=c,mew=1.6,ecolor='#b5b5b5',elinewidth=1.4,zorder=5)
ax.text(2040.4,0,'Steady\nspiral',va='center',color=GREY,fontsize=14.5); ax.text(2040.4,d[-1],'Merger\nin 2083',va='center',color=BLUE,fontsize=14.5,weight='bold')
i=np.argmin(np.abs(y-2035)); ax.plot([2035,2035],[-.6,d[i]+.6],color=GREY,lw=1.1,zorder=2); ax.text(2035,1.4,'17 minutes early\nby 2035',ha='center',va='bottom',color=INK,fontsize=14.5)
ax.set_xlim(1960.5,2040); ax.set_ylim(-33,31); ax.set_xticks(range(1970,2041,10)); ax.set_yticks([-30,-20,-10,0,10,20,30]); ax.set_yticklabels(['−30','−20','−10','0','+10','+20','+30']); ax.set_ylabel('Eclipse timing (minutes; below 0 = early)',color=GREY)
for s in ('top','right','left'): ax.spines[s].set_visible(False)
ax.spines['bottom'].set_color('#cccccc'); ax.tick_params(colors=GREY,length=0); ax.grid(axis='y',color='#ececec',lw=1); ax.set_axisbelow(True)
M=lambda f:Line2D([],[],marker='o',ls='',ms=8,mfc=f,mec=INK,mew=1.6); ax.legend([M('white'),M(INK)],['Published timings, yearly average','TESS, measured here'],loc='lower left',frameon=False,fontsize=14,labelcolor=GREY)
fig.tight_layout(); fig.savefig(H0+'/timing.png'); Image.open(H0+'/timing.png').convert('RGB').save(H0+'/timing.webp',quality=86); print('2035 difference %.1f minutes'%-d[i])
