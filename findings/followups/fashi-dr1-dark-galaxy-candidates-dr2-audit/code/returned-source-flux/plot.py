"""Display each of the ten positive catalogue flux pairs."""
from pathlib import Path
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import pandas as pd

root=Path(__file__).resolve().parent
a=pd.read_csv(root/'returns.csv').sort_values('ratio_bf')
out=root.parents[1]/'assets'/root.name/'flux.png'
out.parent.mkdir(parents=True,exist_ok=True)
ink='#202c3d'
text='#52687a'
teal='#006c71'
red='#aa4b26'
bg='#fbfaf7'
plt.rcParams.update({'font.family':'DejaVu Sans','text.color':ink,'axes.labelcolor':ink,
                     'ytick.color':ink,'xtick.color':text,'axes.spines.top':False,
                     'axes.spines.left':False,'axes.spines.right':False,
                     'axes.spines.bottom':False})
fig=plt.figure(figsize=(9.6,7.5),facecolor=bg)
fig.text(.052,.922,'Ten candidate matches between FASHI releases',size=18.5,weight='bold')
fig.text(.055,.864,'Integrated H I flux in FASHI DR2 divided by the DR1 value',size=14)
ax=fig.add_axes([.374,.191,.56,.586],facecolor='none')
ax.set(xlim=(.19,1.96),ylim=(-.5,9.5),yticks=[],xticks=[.25,.5,.75,1.,1.25,1.5,1.75],
       xticklabels=['0.25','0.5','0.75','1.0','1.25','1.5','1.75'])
ax.tick_params(axis='x',length=0,labelsize=12,pad=6)
for val in [.25,.75,1.25,1.5,1.75]:
    ax.axvline(val,color='#dde4e8',lw=.8,zorder=-1)
ax.axvspan(.19,.5,color='#f8e5d6',zorder=-2)
ax.axvline(.5,color=red,ls='--',lw=1.2,zorder=-1)
ax.axvline(1,color=text,lw=1.4,zorder=-1)
def left(x,y,s,**kw):
    ax.text(x,y,s,transform=ax.get_yaxis_transform(),va='center',clip_on=False,**kw)
for x,s in [(-.567,'DR1 ID'),(-.242,'Separation')]:
    left(x,9.98,s,color=text,weight='bold',size=11)
for x,s,col in [(.5,'Half',red),(1,'Equal',text)]:
    ax.text(x,9.98,s,ha='center',va='center',color=col,weight='bold',size=11)
for num,(_,r) in enumerate(a.iterrows()):
    y=9-num
    left(-.567,y,str(r.dr1),size=12.6,weight='bold' if r.both_half else 'normal')
    left(-.06,y,f'{r.sep_arcsec:.2f}″',ha='right',color=text,size=12)
    ax.plot([r.ratio_bf,r.ratio_sum],[y+.105,y-.105],color='#a6b5be',lw=1.35,zorder=1)
    ax.scatter(r.ratio_bf,y+.105,c=teal,edgecolors=bg,linewidth=.9,s=87,marker='o',zorder=2,
               label='Fitted flux' if num==0 else '')
    ax.scatter(r.ratio_sum,y-.105,c=red,edgecolors=bg,linewidth=.9,s=79,marker='D',zorder=3,
               label='Direct sum' if num==0 else '')
fig.legend(loc='lower left',bbox_to_anchor=(.038,.031),ncol=2,frameon=False,
           fontsize=12,handletextpad=.3,columnspacing=1.3)
fig.text(.485,.064,'Separation of published radio positions',size=11.2,color=text)
fig.savefig(out,dpi=130)
