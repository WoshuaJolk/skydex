# draws the picture on the page: how bright the brightest star of the night sky is at each time, from 5 million years ago to 5 million years ahead
import importlib.util,numpy as np,pandas as pd,matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt; from matplotlib.lines import Line2D
s=importlib.util.spec_from_file_location('sky','4_sky.py'); sky=importlib.util.module_from_spec(s); s.loader.exec_module(sky)
T,b,w,a,rec=sky.run(N=200,seed=100); names=list(a.name.str.strip()); t=pd.read_csv('timeline.csv'); t['star']=t.star.str.strip()
OLD={'eps CMa','bet CMa','alf Car','zet Lep','alf Tau','alf Aur','alf CMa','alf Lyr','bet Aur','del Sct','gam Dra','ups Lib','omi Her','bet01 Cyg','zet Sgr'}
INK,GREY,LINE,NEW='#191919','#666666','#a9a9a9','#257de0'; plt.rcParams.update({'font.family':['Helvetica Neue','Arial','DejaVu Sans'],'font.size':15})
fig,ax=plt.subplots(figsize=(11.5,6.6),dpi=125); fig.patch.set_facecolor('white')
def track(n,x0,x1):
    i=names.index(n); g=(T>=x0-.001)&(T<=x1+.001); m=np.where(w[g]==i,b[g],np.nan); return T[g],np.nanmedian(m,1)
for r in t.itertuples():
    x,y=track(r.star,r.start,r.end); new=r.star not in OLD; ax.plot(x,y,color=NEW if new else LINE,lw=3.2 if new else 2.6,solid_capstyle='round',zorder=4 if new else 3)
c=sky.run(N=1,central=True); i=list(c[3].name.str.strip()).index('HIP 89825'); g=c[2][:,0]==i; x=T[g]; y=c[1][g,0]; ax.plot(np.r_[x[0],x,x[-1]],np.r_[-1.1,y,-1.1],color=LINE,lw=2.2,zorder=3)
SAY={'Adhara':(-4.4,-3.72,'center'),'Nu Puppis':(-3.36,-2.12,'center'),'Rho Orionis':(-2.84,-2.15,'left'),'Zeta Sagittarii':(-1.08,-1.98,'right'),'Zeta Leporis':(-.82,-2.72,'center'),'Sirius':(.05,-1.7,'center'),'Vega':(.4,-.85,'left'),'Gliese 710':(1.28,-2.88,'center'),'Delta Scuti':(1.42,-1.78,'left'),'40 Serpentis':(2.8,-1.45,'right'),'HD 163547':(2.96,-1.98,'right'),'HD 179939':(3.25,-2.52,'center'),'Albireo':(3.9,-.8,'center'),'HD 34790':(4.72,-1.82,'center')}
N={'Nu Puppis','Rho Orionis','40 Serpentis','HD 163547','HD 179939','HD 34790'}
for k,(x,y,h) in SAY.items(): B=k in('HD 179939','Sirius'); ax.text(x,y,k,ha=h,va='bottom',fontsize=17 if B else 13.5,weight='bold' if B else 'normal',color=INK if k in N or B else GREY,zorder=6)
ax.axvline(0,color='#cfcfcf',lw=1.2,zorder=1); ax.text(.04,.62,'today',color=GREY,fontsize=13)
ax.set_xlim(-5.05,5.05); ax.set_ylim(.75,-4.3); ax.set_xlabel('Millions of years from now',color=GREY); ax.set_ylabel('Magnitude (up = brighter)',color=GREY); ax.set_xticks(range(-5,6)); ax.set_xticklabels([f'{v:+d}'.replace('-','−') if v else '0' for v in range(-5,6)]); ax.set_yticks([0,-1,-2,-3,-4]); ax.set_yticklabels(['0','−1','−2','−3','−4'])
for k in ('top','right','left'): ax.spines[k].set_visible(False)
ax.spines['bottom'].set_color('#cccccc'); ax.tick_params(colors=GREY,length=0); ax.grid(axis='y',color='#ececec',lw=1); ax.set_axisbelow(True)
ax.legend([Line2D([],[],color=NEW,lw=3.2),Line2D([],[],color=LINE,lw=2.6)],['Not a title-holder in earlier lists','Already listed'],loc='upper right',frameon=False,fontsize=13.5,labelcolor=GREY)
fig.tight_layout(); fig.savefig('timeline.png'); from PIL import Image; Image.open('timeline.png').convert('RGB').save('timeline.webp',quality=86)
