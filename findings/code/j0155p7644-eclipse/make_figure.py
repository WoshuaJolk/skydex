"""Draws the figure from the tables and numbers.json. usage: python make_figure.py OUT.webp (needs numpy, matplotlib, pillow)"""
import sys,json; from measure import *; import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt; from PIL import Image
N=json.load(open('numbers.json')); P,T0,W=N['orbit_d'][0],N['mid_eclipse_bjd_tdb'][0],N['width_min'][0]; INK,SEC,GRID,BASE,BLUE,ORANGE='#191919','#666666','#e7e7e7','#c2c2c2','#257de0','#f47230'
plt.rcParams.update({'font.size':11,'axes.edgecolor':BASE,'text.color':INK,'axes.labelcolor':SEC,'xtick.color':SEC,'ytick.color':SEC,'axes.spines.top':False,'axes.spines.right':False})
z,im,ga=read('ztf.csv'),read('images.csv'),read('gaia.csv')
S={'Green light (g), ZTF pictures':group([r for r in im if r['band']=='g'],lambda r:0,lambda r:(float(r['bjd_tdb']),float(r['ratio']),float(r['err']),0)),'Red light (r), ZTF catalogue':group([r for r in z if r['band']=='r'],lambda r:0,lambda r:mag(r,20.)),'All light (G), Gaia':group([r for r in ga if r['band']=='G'],lambda r:0,lambda r:mag(r,19.35))}
fig=plt.figure(figsize=(11.5,7.4)); gs=fig.add_gridspec(3,2,width_ratios=[1.75,1],wspace=.32,hspace=.30,left=.065,right=.985,top=.93,bottom=.085); axs=[fig.add_subplot(gs[i,0]) for i in range(3)]
h=P*24; edges=np.concatenate([np.arange(-.9,-.25,.13)/h*1.0,np.array([-9.1,-4.5,0,4.5,9.1])/60/h,np.arange(.27,2.7,.13)/h]); edges=np.unique(np.round(edges,5))
for a,(name,d) in zip(axs,S.items()):
    D=prepare(d,P,T0,W)[0]; t,f,e,g=D; A=np.column_stack([smooth(t,g,P,T0),-notch(t,P,T0,W)]); c=lsq(A,f,1/e); ng=len(np.unique(g)); G=np.unique(g); lev=np.average(c[:ng],weights=[(g==i).sum() for i in G]); off=np.array([c[list(G).index(i)] for i in g]); y=(f-off+lev)/lev; s=e/lev
    p=((t-T0)/P+.25)%1-.25; a.axvspan(-W/2/60,W/2/60,color='#efefef',lw=0,zorder=0); a.errorbar(p*h,y,s,fmt='.',ms=3,lw=.5,color='#b5b5b5',zorder=1)
    x=np.linspace(-.25,.75,3000); tt=T0+x*P; cv=(lev+smooth(tt,0*tt,P,T0)[:,1:]@c[ng:-1])/lev; a.plot(x*h,cv,'--',color=SEC,lw=1.1,zorder=2); a.plot(x*h,cv-notch(tt,P,T0,W)*c[-1]/lev,color=INK,lw=1.4,zorder=3)
    for lo,hi in zip(edges[:-1],edges[1:]):
        k=(p>=lo)&(p<hi)
        if k.sum()>1: w=1/s[k]**2; m=(y[k]*w).sum()/w.sum(); a.errorbar(np.average(p[k],weights=w)*h,m,(max(1,((y[k]-m)**2*w).sum()/(k.sum()-1))/w.sum())**.5,fmt='o',ms=6.5,mew=1.2,mec='white',color=BLUE,ecolor=BLUE,lw=1.4,zorder=4)
    a.set_title(name,loc='left',fontsize=11.5,color=INK); a.set_ylim(-.35,2.05) if 'Green' in name else a.set_ylim(.35,1.65); a.set_xlim(-.25*h,.75*h); a.grid(axis='y',color=GRID,lw=.8); a.set_axisbelow(True); a.tick_params(length=0)
    if a is not axs[-1]: a.set_xticklabels([])
axs[1].set_ylabel('Light (1 = mean)'); axs[-1].set_xlabel('Hours from mid-eclipse'); axs[0].text(0,1.80,'eclipse',color=SEC,fontsize=10,ha='center')
b=fig.add_subplot(gs[:2,1]); rows=['ZTFJ0011-2033','ZTFJ0151+0456','J0155+7644']; lab=['J0011-2033\n(known pair)','J0151+0456\n(known pair)','J0155+7644\n(this page)']
for i,s in enumerate(rows):
    v,e=N['humps'][s]['g pictures' if s[0]=='J' else 'g']; x=N['green_hump_if_hidden_light_steady'][s]; b.errorbar(100*v,2-i,xerr=100*e,fmt='o',ms=9,color=BLUE,lw=2,mec='white',mew=1.2,zorder=3,label='measured' if i==0 else None); b.plot(100*x,2-i,'D',ms=8,mfc='white',mec=ORANGE,mew=2,zorder=4,label='expected if the hidden\nlight is steady' if i==0 else None)
v,e=N['humps']['J0155+7644']['g catalogue']; b.errorbar(100*v,-.22,xerr=100*e,fmt='o',ms=6,color=BLUE,lw=1.4,alpha=.55,mec='white'); b.text(100*v,-.40,'ZTF catalogue',ha='center',fontsize=9.5,color=SEC); b.text(100*N['humps']['J0155+7644']['g pictures'][0],.13,'pictures',ha='center',fontsize=9.5,color=SEC)
b.set_yticks([2,1,0]); b.set_yticklabels(lab,color=INK); b.set_ylim(-.62,2.45); b.set_xlim(0,42); b.set_xlabel('Strength of the two humps per orbit\nin green light (% of mean light)'); b.grid(axis='x',color=GRID,lw=.8); b.set_axisbelow(True); b.tick_params(length=0); b.set_title('The humps in green light',loc='left',fontsize=11.5); b.legend(frameon=False,loc='upper right',fontsize=10,labelcolor=INK)
fig.savefig('tmp_fig.png',dpi=130); Image.open('tmp_fig.png').convert('RGB').save(sys.argv[1],quality=84,method=6); import os; os.remove('tmp_fig.png'); print(os.path.getsize(sys.argv[1]))
