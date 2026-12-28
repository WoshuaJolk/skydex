"""Create the published plate or a local preview. Run from this directory."""
import io,sys
from check import *
import matplotlib
matplotlib.use('Agg')
from matplotlib import pyplot as plt
from PIL import Image

ink='#152e44'
blue='#08648a'
red='#af4328'
plt.rcParams.update({'font.size':11,'font.family':'DejaVu Sans','text.color':ink,
 'axes.spines.top':False,'axes.spines.right':False,'axes.edgecolor':'#b5c5ca',
 'axes.labelcolor':ink,'axes.grid':True,'grid.color':'#e2eaee','axes.axisbelow':True,
 'xtick.color':'#4a6171','ytick.color':'#4a6171','axes.titleweight':'bold'})
multi=bool(cat[0]['additional_cpd'])
wd=(root/'sectors.csv').exists()
fig,axes=plt.subplots(len(cat),2,figsize=(10,10))
fig.subplots_adjust(left=.098,right=.976,bottom=.089,top=.899,hspace=.81 if len(cat)==3 else .59,wspace=.345)
fig.text(.03,.965,'Multiple periods in two fields' if multi else 'Two periodic white dwarf candidates' if wd else 'Rapidly varying hot subdwarf candidates',weight='bold',size=18)
fig.text(.03,.929,'Primary signal and last component after removing the other fitted terms' if multi else 'Phase folds at the catalogue trial periods  /  positive values indicate brighter light',size=11)
def fold(ax,r,j,colour):
    k=r['key']; band=r['primary']
    t,y,e,g=read(k,'Gaia' if band=='G' else band)
    fs=[float(r['trial_cpd'])]+[float(x) for x in r['additional_cpd'].split('|') if x]
    X=np.column_stack([offsets(g),basis(t,fs)])
    a=np.linalg.lstsq(X/e[:,None],y/e,rcond=None)[0]
    f=fs[j]; co=a[-2*len(fs):].reshape(-1,2)[j]
    ph=(t*f)%1
    signal=y-X@a+basis(ph,[1])@co
    z=np.linspace(0,1,301)
    view=e<500 if multi and band=='G' else np.ones(len(y),bool)
    ax.scatter(ph[view],signal[view],s=15 if len(y)<300 else 8,alpha=.37 if len(y)<300 else .13,color=colour,edgecolors='none',rasterized=True)
    for i in range(14):
        ok=(ph>=i/14)&(ph<(i+1)/14)
        if ok.sum()<2:continue
        w=e[ok]**-2
        ax.errorbar(np.average(ph[ok],weights=w),np.average(signal[ok],weights=w),yerr=1/np.sqrt(w.sum()),color=colour,fmt='o',ms=4.5,lw=1)
    ax.plot(z,basis(z,[1])@co,color=ink,lw=1.8)
    unit={'counts':'counts','percent':'%','mmag':'mmag'}[r['unit']]
    ax.set(xlim=(0,1),xlabel='Phase',ylabel=f'Brightness ({unit})',xticks=[0,.25,.5,.75,1])
    code=r['dreams'] or ('Gaia '+r['gaia'].split()[-1][:4]+'…')
    per=(f'{1440/f:.2f} min' if wd or multi else f'{86400/f:.2f} s')
    ax.set_title((code if j==0 else 'Additional signal')+'  /  '+per,loc='left',fontsize=12,pad=9)
def xp(ax,k):
    x,y,e=np.loadtxt(root/f'{k}_xp.csv',delimiter=',',skiprows=1).T
    m=(x>=370)&(x<=940)
    x,y,e=x[m],y[m]*1e18,e[m]*1e18
    ax.fill_between(x,y-e,y+e,color='#e6a892',alpha=.55)
    ax.plot(x,y,color=red,lw=1.45)
    ax.set(xlim=(370,940),xlabel='Wavelength (nm)',ylabel=r'$F_\lambda$  ($10^{-18}$ W m$^{-2}$ nm$^{-1}$)')
    ax.set_title('Gaia XP  /  mean spectrum',loc='left',fontsize=12,pad=9)
for i,r in enumerate(cat):
    fold(axes[i,0],r,0,blue)
    if multi:fold(axes[i,1],r,-1,red)
    elif (root/(r['key']+'_xp.csv')).exists():xp(axes[i,1],r['key'])
    else:
        ax=axes[i,1]
        for b,c,label in [('ztfg',blue,'g'),('r',red,'r')]:
            t,y,e,g=read(r['key'],b)
            ph=(t*float(r['trial_cpd']))%1
            y=e*project(y/e,offsets(g)/e[:,None])
            for j in range(10):
                ok=(ph>=j/10)&(ph<(j+1)/10)
                if ok.sum()<2:continue
                w=e[ok]**-2
                ax.errorbar(np.average(ph[ok],weights=w),np.average(y[ok],weights=w),yerr=1/np.sqrt(w.sum()),fmt='o',color=c,ms=5,label=label if j==0 else None)
        ax.set(xlim=(0,1),xlabel='Phase (ZTF time origin)',ylabel='Brightness (mmag)')
        ax.legend(ncol=2,frameon=False)
        ax.set_title('ZTF at 92.53 min  /  binned',loc='left',fontsize=12,pad=9)
fig.text(.03,.015,'One Gaia visit with a 595 mmag uncertainty is outside the display. All visits enter the fits and weighted means.' if multi else 'Each row has its own scale. Shading gives marginal XP uncertainties. Photometric phases use survey-specific epochs.',size=10)
buf=io.BytesIO()
fig.savefig(buf,format='png',dpi=145)
im=Image.open(buf).convert('RGB')
target=Path(sys.argv[1]) if len(sys.argv)>1 else root/'preview.webp'
for q in (91,87,84,80,74,70):
    im.save(target,quality=q,method=5)
    if target.stat().st_size<150000:break
print(target,target.stat().st_size)
