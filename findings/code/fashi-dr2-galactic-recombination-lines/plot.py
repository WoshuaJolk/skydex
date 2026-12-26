"""Plot catalogue values with the formal frequency errors only."""
from pathlib import Path
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import pandas as pd

base=Path(__file__).resolve().parent
out=base.parents[1]/'assets'/base.name/'s235.png'
out.parent.mkdir(exist_ok=True,parents=True)
a=pd.read_csv(base/'matches.csv')
a=a[a.wise=='G173.599+02.803'].sort_values('transition')
vref=a.ref_lsr.iloc[0]
ink='#182d43'
light='#5a7086'
colors=['#ab521f','#126b74']
plt.rcParams.update({'font.family':'DejaVu Sans','text.color':ink,'axes.labelcolor':ink,
                     'ytick.color':ink,'xtick.color':light,'axes.spines.top':False,
                     'axes.spines.left':False,'axes.spines.right':False,
                     'axes.spines.bottom':False})
fig=plt.figure(figsize=(8.7,6.6),facecolor='#fbfaf7')
fig.text(.052,.921,'Hydrogen lines toward Sh 2-235',fontsize=23,weight='bold')
fig.text(.055,.856,'One Galactic velocity fits six apparent galaxy signals',fontsize=15)
ax=fig.add_axes([.34,.237,.609,.51],facecolor='none')
ax.set(xlim=(-25.5,-17),ylim=(-.55,5.55),xticks=[-25,-23,-21,-19,-17],yticks=[])
ax.tick_params(axis='x',labelsize=12,length=0,pad=7)
for num in range(6):
    if num%2: ax.axhspan(num-.5,num+.5,xmin=-.478,xmax=1.018,facecolor='#edf1f2',zorder=-2,clip_on=False)
ax.axvline(vref,color=light,ls='--',lw=1.5,zorder=-1)
def text(x,y,value,**kwargs):
    ax.text(x,y,value,transform=ax.get_yaxis_transform(),clip_on=False,va='center',**kwargs)
for x,strg in [(-.462,'Line'),(-.258,'If H I¹'),(0.,'If recombination²')]:
    text(x,5.93,strg,color=light,fontsize=12,weight='bold')
for num,(_,r) in enumerate(a.iterrows()):
    y=5-num
    c=colors[int(r.dr)-1]
    tag=r.transition[:-1]+{'a':'α','b':'β'}[r.transition[-1]]
    text(-.462,y,tag,color=c,fontsize=14,weight='bold')
    text(-.095,y,f'{r.v_opt_hi:,.0f}',fontsize=14,ha='right')
    ax.errorbar(r.v_lsr,y,xerr=r.v_err_quoted,color=c,fmt='o' if r.dr==2 else 's',
                markersize=8,elinewidth=2,capsize=5,capthick=2)
fig.text(.057,.112,'DR2  α',color=colors[1],fontsize=12.5,weight='bold')
fig.text(.195,.112,'DR1  β',color=colors[0],fontsize=12.5,weight='bold')
fig.text(.339,.112,'Dashed line   H91α / H92α at −23.07 km/s',color=light,fontsize=12)
fig.text(.054,.051,'¹ Heliocentric optical velocity     ² Radio velocity (LSRK) ± formal error     •     km/s',fontsize=10.9,color=light)
fig.savefig(out,dpi=130)
