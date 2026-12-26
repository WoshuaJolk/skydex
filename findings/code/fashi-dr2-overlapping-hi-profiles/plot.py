"""Build a static comparison from the measured Arecibo slice and DR2 intervals."""
from pathlib import Path
import pandas as pd
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

base=Path(__file__).resolve().parent
out=base.parents[1]/'assets'/base.name/'kpg601.png'
out.parent.mkdir(parents=True,exist_ok=True)
rows=pd.read_csv(base/'members.csv')
rows=rows[rows.broad_id==20260000105].set_index('role')
profile=pd.read_csv(base/'plot_data.csv')
ink='#182c44'
sub='#54697a'
teal='#00736f'
rust='#ae4c27'
bg='#fcfbf6'
plt.rcParams.update({'font.family':'DejaVu Sans','text.color':ink,'axes.labelcolor':ink,
        'ytick.color':sub,'xtick.color':sub,'axes.spines.top':False,
        'axes.spines.left':False,'axes.spines.right':False,'axes.spines.bottom':False})
fig=plt.figure(figsize=(9.5,7.9),facecolor=bg)
fig.text(.05,.928,'Two galaxies, three FAST catalogue entries',size=20,weight='bold')
fig.text(.053,.871,'Arecibo H I spectrum toward IC 5374 and IC 5375',size=15)
ax=fig.add_axes([.125,.474,.822,.328],facecolor='none')
bars=fig.add_axes([.125,.182,.822,.222],facecolor='none',sharex=ax)
x,y=profile.cz_kms.to_numpy(),profile.smooth3_mjy.to_numpy()
ax.fill_between(x,0,y,color='#d5e5eb')
ax.plot(x,y,color=ink,lw=1.65)
ax.axhline(0,color=sub,lw=.75)
ax.set(yticks=[-5,0,5,10,15],ylabel='Flux density (mJy)',ylim=(min(y)*1.09,max(y)*1.09))
ax.yaxis.label.set_size(12)
ax.tick_params(length=0,labelsize=11,labelbottom=False)
for panel in [ax,bars]:
    panel.set(xlim=(8580,9620),xticks=[8600,8800,9000,9200,9400,9600])
    panel.set_axisbelow(True)
    panel.grid(axis='x',lw=.75,alpha=.38,color='#9bb0ba',linestyle='--')
fig.text(.058,.427,'FAST integration windows',size=13,weight='bold')
fig.text(.597,.427,'Fitted flux in Jy km/s',size=12.4,color=sub)
for label,col,lev in [('low',teal,2),('high',rust,1),('mid',ink,0)]:
    r=rows.loc[label]
    start,end=r.opt_min,r.opt_max
    bars.plot([start,end],[lev,lev],color=col,lw=4,solid_capstyle='round')
    bars.scatter([r.v_opt],[lev],color=col,edgecolors=bg,s=84,zorder=3)
    bars.text(start,lev+.18,f'…{int(r.fashi_id)%1000:03d}     {r.S_bf/1000:.2f}',size=11.8,
              color=col,weight='bold',ha='left',va='bottom')
bars.set(yticks=[],ylim=(-.28,2.68))
bars.tick_params(length=0,pad=7,labelsize=11.3)
bars.set_xlabel('Heliocentric optical velocity (km/s)',fontsize=12.2,labelpad=7)
fig.text(.054,.041,'AGC 331074  •  Three-channel mean. Dots mark the FAST velocities. Labels give the last three ID digits.',size=10.45,color=sub)
fig.savefig(out,dpi=125)
