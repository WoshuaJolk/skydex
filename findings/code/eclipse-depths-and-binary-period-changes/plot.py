"""Regenerate the Skydex figure with Matplotlib. Output goes to the current directory."""
from contextlib import redirect_stdout
from io import StringIO
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from verify import ztf

with redirect_stdout(StringIO()):
    data=[ztf(stage) for stage in ['first','second']]
paper='#fbfaf6'
ink='#132f3b'
sub='#425964'
colors=['#697887','#00685e']
fig=plt.figure(figsize=(11.2,7.25),facecolor=paper)
fig.text(.047,.91,'Orbital period changes in two ZTF samples',fontsize=24,weight='bold',color=ink)
fig.text(.049,.848,'Dots show group means. Lines span the 95% confidence intervals.',fontsize=15,color=sub)
ax=fig.add_axes([.317,.21,.62,.53],facecolor=paper)
ax.set(xlim=(-18,32),ylim=(-.5,2.5))
for x in (-10,0,10,20,30):
    ax.axvline(x,color='#577380' if x==0 else '#d9dfdc',lw=1.7 if x==0 else .9,zorder=1)
for i in (.5,1.5):
    ax.axhline(i,xmin=-.45,xmax=1.025,clip_on=False,lw=.9,color='#d3ddd9')
for j,(key,name) in enumerate([('E','Nearly equal eclipses'),('U','Unequal eclipses'),('S','Short-period controls')]):
    y=2-j
    ax.text(-37.4,y+.07,name,va='center',fontsize=15.4,weight='bold',clip_on=False,color=ink)
    ax.text(-37.4,y-.15,f"{data[0][key][0]:,}  /  {data[1][key][0]:,} systems",fontsize=12.4,va='center',color=sub,clip_on=False)
    for i,result in enumerate(data):
        n,m,s=result[key]
        yy=y+(.145 if i==0 else -.145)
        ax.errorbar(m,yy,xerr=1.96*s,fmt='o',mfc=paper if i==0 else colors[i],mec=colors[i],
                    color=colors[i],ms=9.4 if i==0 else 10.3,mew=2,elinewidth=1.9 if i==0 else 3.1,capsize=5,zorder=3,
                    label=(['First sample','Second sample'][i] if j==0 else None))
        ax.text(m+(1 if m>0 else -1)*(1.96*s+1),yy,f"{m:+.1f}".replace('-','−'),va='center',
                ha='left' if m>0 else 'right',fontsize=13,
                weight='bold' if i else 'normal',color=colors[i],clip_on=False)
ax.set_yticks([])
ax.set_xticks([-10,0,10,20,30],['−10','0','+10','+20','+30'])
ax.tick_params(length=0,pad=9,labelsize=14,colors=ink)
ax.spines[:].set_visible(False)
ax.legend(loc='lower center',bbox_to_anchor=(.46,.99),ncol=2,frameon=False,fontsize=13.8,
          handlelength=3,labelcolor=ink,handletextpad=.15,borderaxespad=0)
ax.set_xlabel('Mean fractional period change (10⁻⁸ per year)',fontsize=15,labelpad=12,color=ink)
fig.text(.049,.047,'Negative values indicate shortening periods. Positive values indicate lengthening periods.',fontsize=13.1,color=sub)
fig.savefig('period-rates.png',dpi=135,facecolor=paper,metadata={'Software':'Matplotlib'})
