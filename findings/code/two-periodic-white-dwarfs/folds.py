"""Plot Gaia G series and the inverse-variance sinusoid at each listed period."""
from pathlib import Path
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import csv,sys
from PIL import Image
from io import BytesIO
w=Path(__file__).resolve().parent
def axes(ax,r):
    a=np.loadtxt(w/r['file'],skiprows=1,delimiter=',')
    t,y,e=a[a[:,0].argsort(),:3].T
    p=float(r['period_min'])
    x=((t-t[0])*1440/p)%1
    mat=lambda x:np.stack([np.ones_like(x),np.cos(2*np.pi*x),np.sin(2*np.pi*x)],axis=1)
    c=np.linalg.lstsq(mat(x)/e[:,None],y/e,rcond=None)[0]
    z=np.linspace(0,1,256)
    high=r['gaia_id'].startswith('6264')
    if high:ax.set_ylim(-180,330)
    for i,sl in enumerate([slice(None,len(t)//2),slice(len(t)//2,None)]):
        ax.scatter(x[sl],y[sl],s=16,color=['#007779','#cc5122'][i],alpha=.78,edgecolors='none')
    ax.plot(z,mat(z)@c,lw=1.65,color='#112e48')
    if high:ax.annotate('+1230 mmag',xy=(x[y.argmax()],320),xytext=(.5,200),ha='center',fontsize=8,arrowprops={'arrowstyle':'->','color':'#405568'})
    ax.set(xlim=(0,1),xticks=[0,.25,.5,.75,1],ylabel=r['unit'])
    ax.set_title(r['gaia_id']+'   /   '+f'{p:.5f} min',loc='left',size=10,fontweight='bold')
    ax.grid(axis='y',alpha=.2)
    ax.set_axisbelow(True)
    ax.spines[['right','top']].set_visible(False)
    ax.tick_params(labelsize=8)
if __name__=='__main__':
    rows=list(csv.DictReader((w/'sample.csv').open(encoding='utf8')))
    fig,axs=plt.subplots(5,2,figsize=(10.7,14.1))
    fig.subplots_adjust(left=.08,bottom=.075,top=.91,right=.975,wspace=.23,hspace=.56)
    for ax,r in zip(axs.flat,rows[:6]):axes(ax,r)
    axes(axs[3,0],rows[7])
    axes(axs[4,0],rows[6])
    from double5377 import data, short, design, gid
    ax=axs[3,1]
    t,y,e=data()
    x=((t-t[0])*1440/(2*short))%1
    b=np.linalg.lstsq(design(x,[1,2,3,4])/e[:,None],y/e,rcond=None)[0]
    z=np.linspace(0,1,500)
    for sl,col in [(slice(0,len(x)//2),'#007779'),(slice(len(x)//2,None),'#cc5122')]:
        ax.scatter(x[sl],2500*np.log10(y[sl]),s=16,color=col,alpha=.78,edgecolors='none')
    ax.plot(z,2500*np.log10(design(z,[1,2,3,4])@b),color='#112e48',lw=1.65)
    ax.set(xlim=(0,1),xticks=[0,.25,.5,.75,1],ylabel='mmag')
    ax.set_title(gid+'   /   268.533 min',loc='left',size=10,fontweight='bold')
    ax.spines[['right','top']].set_visible(False)
    ax.tick_params(labelsize=8)
    ax.grid(axis='y',alpha=.2)
    ax=axs.flat[-1]
    x,y,e=np.loadtxt(w/'a_xp.csv',delimiter=',',skiprows=1).T
    ax.plot(x,y*1e18,c='#6849a3')
    ax.fill_between(x,(y-e)*1e18,(y+e)*1e18,color='#6849a3',alpha=.18)
    ax.set(xlim=(370,940),xlabel='Wavelength (nm)',ylabel='Flux density (10$^{-18}$ W m$^{-2}$ nm$^{-1}$)')
    ax.set_title('5289797720233463168   /   Gaia XP mean spectrum',size=10,fontweight='bold',loc='left')
    ax.spines[['right','top']].set_visible(False)
    fig.text(.08,.963,'Eight white dwarf candidates   /   Gaia G phase curves',fontsize=17,weight='bold',color='#112e48')
    fig.text(.08,.935,'First half',color='#007779')
    fig.text(.19,.935,'Second half',color='#cc5122')
    fig.text(.32,.935,'Phase zero is the first visit. Row four compares the two folds of one star.',fontsize=10)
    fig.text(.08,.014,'Phase spans one cycle. Each panel has its own scale. One high point is marked by an arrow and included in the fit.',fontsize=9)
    b=BytesIO()
    fig.savefig(b,dpi=128,format='png')
    Image.open(b).convert('RGB').save(sys.argv[1],quality=80,method=6)

