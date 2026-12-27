"""Plot the Gaia and ZTF measurements with their recorded time systems."""
from pathlib import Path
import csv
import numpy as np
import matplotlib
matplotlib.use('Agg')
from matplotlib import pyplot as plt

def read(file):
    return list(csv.DictReader(file.open(encoding='utf8')))

def draw(root,save_to):
    pairs={'gaia-white-dwarf-period-tests':['30012303751796864','4525742661987823104'],
           'gaia-four-block-periods':['1844934228843660544','1991928178879112960'],
           'gaia-periodic-fields':['5711519184637739648','2414702734902984704']}
    targets=pairs[root.name]
    ref={r.get('id',r.get('source_id')):float(r['period_min']) for r in read(root/'catalog.csv')}
    gaia=[x for f in list(root.glob('visits*.csv'))+list(root.glob('photometry.csv')) for x in read(f)]
    ztf=[x for f in root.glob('ztf_epochs_*.csv') for x in read(f)]
    link={(r['source_id'],r['band']):r['oid'] for r in read(root/'ztf_targets.csv')}
    fig,panels=plt.subplots(3,2,figsize=(10.6,6.9),dpi=130,sharex=True)
    fig.subplots_adjust(top=.838,bottom=.16,left=.088,right=.98,hspace=.18,wspace=.21)
    fig.text(.05,.948,'How the brightness changes over one cycle',fontsize=17,color='#102f4a',weight='bold')
    for j,sid in enumerate(targets):
        p=ref[sid]
        label=f'{p*60:.4f} s' if p<5 else f'{p:.5f} min'
        panels[0,j].set_title('Gaia DR4 '+sid+'   /   '+label,fontsize=10.5,pad=11,color='#13283b',weight='bold')
        for k,(name,colour) in enumerate([('Gaia G','#255587'),('ZTF g','#00775c'),('ZTF r','#b43d24')]):
            ax=panels[k,j]
            if k==0:
                a=[r for r in gaia if r.get('source_id',r.get('id'))==sid and r.get('band','G')=='G']
                t=np.array([float(r.get('day',r.get('t_day'))) for r in a])
                y=np.array([float(r.get('mmag',r.get('brightness'))) for r in a])
            else:
                oid=link[(sid,'zg' if k==1 else 'zr')]
                a=[r for r in ztf if r['oid']==oid]
                t=np.array([float(r['hjd']) for r in a])-2455197.5
                y=-1000*np.array([float(r['mag']) for r in a])
            y-=np.median(y)
            ph=t*1440/p%1
            ax.axhline(0,ls=':',lw=.75,color='#919baa')
            ax.scatter(ph,y,c=colour,s=10 if not k else 6,alpha=.43 if not k else .21,linewidths=0)
            med=[np.median(y[(ph*16).astype(int)==b]) if np.any((ph*16).astype(int)==b) else np.nan for b in range(16)]
            ax.plot((np.arange(16)+.5)/16,med,'o-',markersize=3.5,lw=1.7,c=colour)
            ax.text(.025,.87,f'{name}    {len(y):,} visits',transform=ax.transAxes,fontsize=9.2,color=colour,weight='bold',bbox=dict(fc='white',ec='none',pad=1,alpha=.87))
            for s in ('top','right'):ax.spines[s].set_visible(False)
            ax.tick_params(colors='#536273',labelsize=8)
            ax.set_xticks([0,.25,.5,.75,1])
            ax.set_xlim(0,1)
            limit=65 if root.name=='gaia-white-dwarf-period-tests' else (235 if j==1 or root.name=='gaia-four-block-periods' else 105)
            ax.set_ylim(-limit,limit*1.2)
            if not j:ax.set_ylabel('mmag',fontsize=9)
            if k==2:ax.set_xlabel('Phase',fontsize=9)
    fig.text(.05,.043,'Brighter is up. Dots are measurements. Lines join 16 bin medians. Extreme points outside the frame enter the analysis.',fontsize=9,color='#35475c')
    fig.text(.05,.016,'Each column uses the Gaia period. Gaia and ZTF use their own time standards, so compare shapes rather than absolute phase.',fontsize=9,color='#35475c')
    fig.savefig(save_to,format='webp',pil_kwargs={'quality':83,'method':5})
    plt.close(fig)
if __name__=='__main__':
    draw(Path(__file__).resolve().parent,'ztf_folds.webp')

