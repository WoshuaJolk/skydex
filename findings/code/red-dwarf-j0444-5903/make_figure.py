"""Draws the figure from the tables in this folder.   uv run --with numpy,scipy,matplotlib,pillow python make_figure.py OUT.webp"""
import sys, io, numpy as np, matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt; from PIL import Image
from measure import *
INK,SEC,GRID,BLUE,ORANGE='#191919','#666666','#e7e7e7','#257de0','#f47230'
plt.rcParams.update({'font.size':12,'font.family':'DejaVu Sans','axes.edgecolor':'#c2c2c2','axes.labelcolor':INK,'xtick.color':SEC,'ytick.color':SEC,'text.color':INK,'axes.spines.top':False,'axes.spines.right':False})
fig=plt.figure(figsize=(13,8.2)); gs=fig.add_gridspec(2,2,width_ratios=[1,1.45],height_ratios=[1.25,1],left=.035,right=.985,top=.90,bottom=.085,wspace=.13,hspace=.38); a=fig.add_subplot(gs[:,0]); b=fig.add_subplot(gs[0,1]); c_=fig.add_subplot(gs[1,1])
for n,i in enumerate(np.argsort(phi)):
    k=(Q[:,0]==i+1)&(Q[:,1]>8142)&(Q[:,1]<8243); w_,y=Q[k,1],Q[k,2]; M=np.median(y); o=(6-n)*.62; r=SO[i][0]; a.step(w_,y/M+o,where='mid',c='#9c9c9c',lw=1); g_=np.linspace(8142,8243,400); a.plot(g_,SOD(r,g_)/M+o,c=BLUE,lw=2)
    for l in(8185.505,8197.077): a.plot([l*(1+v[i]/C)]*2,[o+.50,o+.56],c=INK,lw=1.6)
    a.text(8142,o+1.165,f'{phi[i]:.2f}:  {v[i]:+.0f} km/s'.replace('-','\u2212'),ha='left',fontsize=10.5,color=INK)
a.set_yticks([]); a.spines['left'].set_visible(False); a.set_xlabel('wavelength (Å, vacuum)'); a.set_title('Two sodium lines move (orbital phase: velocity)',loc='left',fontsize=13); a.set_xlim(8140,8245); a.set_ylim(.42,5.1)
x=np.linspace(0,1,400); lk=orbit(v,ev,P,'locked')[1]; hk=orbit(vh,eh,P,'locked')[1]
for X in(b,c_): X.grid(axis='y',color=GRID,lw=.8); X.set_axisbelow(True); X.set_xlim(0,1)
b.plot(x,lk[0]+lk[1]*np.sin(TAU*x),c=BLUE,lw=2); b.plot(x,hk[0]+hk[1]*np.sin(TAU*x),c=ORANGE,lw=2,ls=(0,(5,2))); b.errorbar(phi,v,ev,fmt='o',ms=8,c=BLUE,mec='white',mew=1,label='sodium, from the red dwarf'); b.errorbar(phi,vh,eh,fmt='s',ms=7.5,c=ORANGE,mec='white',mew=1,label='hydrogen glow (H-alpha)'); b.set_ylabel('velocity (km/s)'); b.legend(frameon=False,loc='upper right',fontsize=11); b.set_ylim(-290,390); b.set_title('Velocity: one swing per orbit',loc='left',fontsize=13)
q=((t-TF)/P)%1; _,cc,_=sine(f,s); c_.errorbar(q,m,np.hypot(e,0),fmt='o',ms=6,c='#666666',mec='white',mew=.6,elinewidth=1); tt=TF+x*P; c_.plot(x,cc[0]+cc[1]*np.cos(TAU*f*(tt-T0))+cc[2]*np.sin(TAU*f*(tt-T0)),c=INK,lw=2); c_.invert_yaxis(); c_.set_ylabel('Gaia G (magnitude)'); c_.set_xlabel('orbital phase (165.827 minutes; 0 = red dwarf in front)'); c_.set_title('Light: two humps per orbit, 67 Gaia visits 2014 to 2020',loc='left',fontsize=13)
fig.text(.035,.955,'J0444\u22125903: a red dwarf circling an unseen star every 165.8 minutes',fontsize=16,weight='bold')
z=io.BytesIO(); fig.savefig(z,dpi=125); im=Image.open(z).convert('RGB'); im.save(sys.argv[1],quality=86,method=6); print(im.size)
