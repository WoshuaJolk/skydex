"""Render the diagnostic from the packaged counts. Supply an output .png path."""
import sys
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.ticker import PercentFormatter
import audit

n, vh, uh, vl, ul, meta = audit.load()
teal, gold, ink, muted = '#007970','#aa501e','#132e45','#486170'
fig = plt.figure(figsize=(11,8),dpi=115,facecolor='white')
def text(x,y,t,s=14,c=ink,b=False,align='left'):
    fig.text(x,y,t,fontsize=s,color=c,weight='bold' if b else 'normal',ha=align)
text(.06,.94,'M33    /    WISE W2 CATALOG RETENTION',13,teal,True)
text(.06,.87,'The difference is largest at high W1 ranks',23,ink,True)
text(.06,.815,'73 matched pairs without a W1 reference  •  292 visits per group at each rank',14,muted)
ax=fig.add_axes([.27,.43,.66,.31])
for y,x,c in [(3,vh,teal),(2,uh,gold),(.45,vl,teal),(-.55,ul,gold)]:
    ax.barh(y,100*x/n,height=.69,color=c)
    ax.text(100*x/n+1,y,f'{100*x/n:.1f}%   ({x}/{n})',va='center',fontsize=14,color=ink,weight='bold')
    ax.text(-1.1,y,'Variables' if c==teal else 'Unflagged',va='center',ha='right',fontsize=14,color=c)
for y,label in [(2.5,'High'),(-.05,'Low')]:
    ax.text(-20.8,y,label,va='center',fontsize=15,weight='bold',color=ink)
ax.set_xlim(0,70)
ax.set_ylim(-1.2,3.65)
ax.set_yticks([])
ax.set_xticks(range(0,61,10))
ax.xaxis.set_major_formatter(PercentFormatter(100,0))
ax.set_axisbelow(True)
ax.tick_params(axis='x',labelsize=12,colors=muted,length=0,pad=7)
ax.grid(axis='x',color='#d8e4e9',lw=1)
for spine in ax.spines.values():spine.set_visible(False)
text(.06,.317,'High-minus-low difference between groups',16,ink,True)
text(.06,.265,'Calculated from the counts above',14,muted)
text(.94,.265,f'{100*((vh-vl)-(uh-ul))/n:+.1f} percentage points',15,teal,True,'right')
text(.06,.210,'Reported 95% sky-cell interval',14,muted)
low,high=[100*meta['interval'][k+'_fraction'] for k in ['lower','upper']]
text(.94,.210,f'{low:+.1f} to {high:+.1f} points',14,ink,True,'right')
text(.06,.155,'Reported range across maximum matches',14,muted)
low,high=[100*x/n for x in meta['reported_net_visits']['maximum_size']]
text(.94,.155,f'{low:+.1f} to {high:+.1f} points',14,ink,True,'right')
text(.06,.081,'The interval resamples sky cells. The range changes the pairing on observed dates.',12,muted)
text(.06,.039,'McQuinn et al. (2007)   /   time-resolved unWISE   /   unTimely   •   W. Strinz',11,muted)
fig.savefig(sys.argv[1],dpi=115,facecolor='white',metadata={'Software':'Matplotlib'})
