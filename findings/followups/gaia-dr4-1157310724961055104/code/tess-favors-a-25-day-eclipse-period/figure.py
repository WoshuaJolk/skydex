"""Render the timing comparison from unflagged TESS and ASAS-SN observations."""
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import numpy as np
from check import read,eb,Time,good,t,s,T0,predicted
from ground import P,T,epochs
ink='#17364e'
teal='#00746e'
gold='#bb511b'
muted='#577083'
plt.rcParams.update({'axes.edgecolor':'#b5c6cf','font.size':12,'text.color':ink,'axes.labelcolor':ink,
                     'axes.spines.top':False,'axes.spines.right':False,'xtick.color':muted,'ytick.color':muted})
fig=plt.figure(figsize=(11,7.45),dpi=142)
gs=fig.add_gridspec(2,2,left=.101,right=.965,top=.934,bottom=.116,hspace=.69,wspace=.19,height_ratios=[.9,1.14])
ax=fig.add_subplot(gs[0,:])
# Only continuous runs of unflagged samples, without connecting across gaps.
x=t[good]
y=s.target.values[good]/np.median(s.target.values[good])*100
for r in np.split(np.arange(len(x)),np.flatnonzero(np.diff(x)>.012)+1):
    ax.plot(x[r],y[r],color=teal,lw=1.15)
for z in predicted():
    if z['n']>0: ax.axvline(z['t'],ls='--',color=gold,lw=1.4,zorder=-1)
ax.set(xlim=(2692.4,2718.2),ylim=(55,111),xticks=np.arange(2693,2719,3),yticks=[60,80,100],
       ylabel='Relative flux (%)',xlabel='Time (BJD TDB − 2,457,000)')
ax.set_title('TESS Sector 51',loc='left',fontsize=15,weight='bold',pad=9,color=ink)
ax.set_title('Dashes mark expected eclipses at 4.389 days during coverage',loc='right',fontsize=12,color=gold,pad=9)
ax.annotate('Deep eclipse',xy=(2714.97,63),xytext=(2708.55,68),va='center',weight='bold',color=teal,
            arrowprops=dict(arrowstyle='->',color=teal,lw=1.3))
ax.text(2701.35,85,'5.79 days without a gap',ha='center',fontsize=11,
        bbox={'facecolor':'white','edgecolor':'none','pad':2})
a=read('ground')
a['ratio']=a.norm/a.reference
anchor=T-2457000
ps=1/eb.frequency
day=eb.reference_time+eb.derived_primary_ecl_phase*ps
k=np.rint((a.t+1802.5-day)/ps).astype(int)
short=Time(2455197.5+day+k*ps,format='jd',scale='tcb').tdb.jd-2457000
for j,(period,cyc,delta,color) in enumerate([(ps,k,a.t-short,gold),
        (P,np.rint((a.t-anchor)/P).astype(int),(a.t-anchor+P/2)%P-P/2,teal)]):
    ax=fig.add_subplot(gs[1,j])
    # One value per cycle in the central window. Show the flanks in adjacent
    # equal-width bins, also aggregated by cycle, with x at median sample time.
    src=a.assign(cycle=cyc,hour=delta*24,bin=np.rint(delta/.07))
    src=src[abs(src.bin)<=3]
    tab=src.groupby(['bin','cycle'])[['hour','norm']].median().reset_index()
    mid=tab.bin==0
    ax.axhspan(99.7,100.3,color='#98aab5')
    ax.axvspan(-.84,.84,color=color,alpha=.08)
    ax.scatter(tab.hour[~mid],100*tab.norm[~mid],s=17,color='#8297a7',alpha=.62,lw=0)
    ax.scatter(tab.hour[mid],100*tab.norm[mid],s=39,color=color,edgecolors='white',lw=.65)
    ax.set(xlim=(-5.9,5.9),xticks=[-5,-2.5,0,2.5,5],ylim=(30,137),yticks=np.arange(40,131,20))
    ax.set_title(f'ASAS-SN  ·  {period:.5f} days',color=ink,pad=12,fontsize=14,loc='left',weight='bold')
    if j==0: ax.set_ylabel('Relative flux (%)')
    med=100*tab.norm[mid].median()
    ax.text(.5,.057 if j==0 else .88,f'{sum(mid)} cycles   /   {med:.0f}% median flux',color=color,weight='bold',
            transform=ax.transAxes,ha='center',bbox={'facecolor':'white','alpha':.84,'edgecolor':'none','pad':2})
fig.text(.53,.031,'Hours from predicted eclipse center',fontsize=13,ha='center')
fig.savefig('figure.webp',pil_kwargs={'quality':91})
