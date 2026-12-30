from check import read, series, dt, root, np
import matplotlib.pyplot as plt
from scipy.stats import binned_statistic
import io
from PIL import Image
plt.rcParams.update({'font.size':10,'axes.spines.top':False,'axes.spines.right':False,'axes.edgecolor':'#afbec7','text.color':'#183348'})
fig,axs=plt.subplots(3,2,figsize=(10.6,8.4))
fig.subplots_adjust(left=.095,right=.98,top=.87,bottom=.085,wspace=.24,hspace=.76)
fig.text(.065,.944,'Two narrow dips and a broader cycle',fontsize=20,weight='bold')
fig.text(.065,.904,'TESS or ZTF profiles at left. Gaia G visits at right. Each point at right represents one visit.',fontsize=11)
for j,(r,(period,epoch,w,title)) in enumerate(zip(read('catalog.csv'),[(420.3340645,2941.5369589,10.02,'TIC 444988803'),(508.9715629,4328.1449483,13.85,'PB 9253'),(92.40996945,2500,0,'MGAB-V3397')])):
    a,b=axs[j]
    sid=r['source_id']
    ga=[v for v in read('gaia.csv') if v['source_id']==sid]
    span=period/2
    for ax in (a,b):
        ax.axhline(0,color='#d0dce0',lw=.85)
        if w:ax.axvspan(-w/2,w/2,color='#ebd9a3',alpha=.55)
        ax.set_xlabel('Minutes from predicted centre' if w else 'Minutes from phase zero')
    a.set_title(title+'   /   %.3f min'%period,loc='left',weight='bold')
    b.set_title('Gaia DR4 '+sid,loc='left',weight='bold')
    if w:
        arr=[(dt(t,period/1440,epoch),y) for sec,t,y in series(sid[:4]) if sec!=4]
        x,y=np.hstack(arr)
        bins=np.arange(-63,64,3)
        v=binned_statistic(x,y,statistic='mean',bins=bins)[0]
        a.plot(bins[:-1]+1.5,v,color='#176780',marker='o',ms=3)
        a.set_ylabel('TESS residual (scaled)')
    else:
        for band,color in [('zg','#16805e'),('zr','#c9542a')]:
            z=[v for v in read('ztf.csv') if v['source_id']==sid and v['band']==band]
            x,y=np.array([(float(v['btjd']),float(v['rel'])) for v in z]).T
            bins=np.linspace(-span,span,29)
            v=binned_statistic(dt(x,period/1440,epoch),y,statistic='median',bins=bins)[0]
            a.plot((bins[1:]+bins[:-1])/2,v,color=color,marker='o',ms=3,label=band[1])
        a.legend(frameon=False,ncol=2)
        a.invert_yaxis()
        a.set_ylabel('ZTF offset (mag)')
    x,y,m=np.array([(float(v['btjd']),float(v['dG']),int(v['deep'])) for v in ga]).T
    b.scatter(dt(x,period/1440,epoch),y,s=14+14*m,c=np.where(m>0,'#c9542a','#176780'),alpha=.85,edgecolors='none')
    b.invert_yaxis()
    b.set_ylabel('G minus median (mag)')
buf=io.BytesIO()
fig.savefig(buf,format='png',dpi=152)
Image.open(buf).convert('RGB').save(root/'profiles.webp',quality=86)
