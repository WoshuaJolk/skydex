"""Draw from the same measurements as check.py. Use a common time origin within each survey."""
from check import *
import matplotlib.pyplot as plt
from matplotlib.ticker import MaxNLocator
from PIL import Image
from io import BytesIO

fig, axes = plt.subplots(2,3,figsize=(13,7.5),dpi=136)
fig.subplots_adjust(left=.075,right=.975,top=.88,bottom=.125,hspace=.70,wspace=.28)
for y,text in [(.95,'A    One 55.18-minute cycle seen in three surveys'),(.47,'B    Three signals in ZTF after fitting the other two')]:
    fig.text(.075,y,text,size=17,weight='bold',color='#182e43')
def fold(ax,t,y,p,color,n,offset=0):
    ph=((t-offset)*1440/p)%1
    grid=(np.arange(n)+.5)/n
    parts=[y[(ph*n).astype(int)==k] for k in range(n)]
    vals=np.array([np.median(a) if len(a) else np.nan for a in parts])
    errors=np.array([1.253*np.std(a)/len(a)**.5 if len(a)>1 else np.nan for a in parts])
    ax.errorbar(grid,vals,yerr=errors,fmt='o-',lw=1.5,ms=4,color=color,elinewidth=.95)
for j,(b,col,name,n) in enumerate([('G','#455e91','Gaia G',12),('zr','#b04424','ZTF r',28),('s81','#007e78','TESS sector 81',32)]):
    ax=axes[0,j]
    t,y,e=data('A',b)
    t=t-t.min()
    if j<2:y=y*1000
    ax.scatter((t*1440/55.18165)%1,y,s=[12,5,3][j],color=col,alpha=[.4,.13,.045][j],linewidth=0)
    fold(ax,t,y,55.18165,col,n)
    ax.set_title(name,loc='left',fontsize=12)
    ax.set_ylabel('Brightening (mmag)' if j<2 else 'Flux change (e⁻/s)')
    if j==2:ax.set_ylim(*np.quantile(y,[.003,.997]))
for j,p in enumerate(periods):
    ax=axes[1,j]
    for b,col in [('zg','#007e78'),('zr','#b04424')]:
        t,y,e=data('B',b)
        r,_=residual(t,y,e,np.delete(freq,j))
        fold(ax,t,r*1000,p,col,18)
    ax.set_title(f'{p:.5f} min',loc='left',fontsize=12)
    if j==0:ax.set_ylabel('Residual (mmag)')
    lim=[40,38,26][j]
    ax.set_ylim(-lim,lim)
for ax in axes.flat:
    ax.set_xlim(0,1)
    ax.set_xticks([0,.25,.5,.75,1],['0','.25','.5','.75','1'])
    ax.yaxis.set_major_locator(MaxNLocator(nbins=5))
    ax.grid(axis='y',color='#dee6ed',lw=.75)
    ax.spines[['top','right']].set_visible(False)
    ax.spines[['left','bottom']].set_color('#b1c0cb')
    ax.tick_params(colors='#34485c',labelsize=10)
fig.text(.075,.052,'Phase over one cycle. A starts at the first point in each series. B uses a shared ZTF epoch.',fontsize=10,color='#34485c')
fig.text(.83,.052,'ZTF g',color='#007e78',weight='bold',size=12)
fig.text(.91,.052,'ZTF r',color='#b04424',weight='bold',size=12)
buf=BytesIO()
fig.savefig(buf,format='png')
img=Image.open(buf).convert('RGB')
img.save('folds.webp',quality=87)

