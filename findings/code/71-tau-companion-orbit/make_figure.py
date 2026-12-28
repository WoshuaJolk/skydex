"""Draws the figure from figure_draws.csv (made by fit_orbit.py) and velocities.csv. Needs numpy, scipy, emcee, matplotlib, pillow."""
import csv,os,numpy as np,matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt; from matplotlib.patches import Ellipse; from fit_orbit import light,HU
H=os.path.dirname(os.path.abspath(__file__))+'/'; OUT=os.environ.get('OUT',H+'../../assets/71-tau-companion-orbit'); INK,SOFT,GRID,BLUE,ORANGE,AQUA,PLUM='#191919','#666666','#e6e6e6','#257de0','#f47230','#00b894','#a3409a'
plt.rcParams.update({'font.size':11,'font.family':'DejaVu Sans','text.color':INK,'axes.labelcolor':SOFT,'xtick.color':SOFT,'ytick.color':SOFT,'axes.edgecolor':GRID})
D={}; [D.setdefault(r[0],{}).setdefault(int(r[1]),[]).append((float(r[2]),float(r[3]))) for r in list(csv.reader(open(H+'figure_draws.csv')))[1:]]
fig=plt.figure(figsize=(11,11)); a=fig.add_axes([.085,.5,.47,.385]); m=fig.add_axes([.64,.5,.345,.385]); b=fig.add_axes([.085,.045,.895,.32])
def head(x,l,t,s,y=None): y=y or x.get_position().y1; fig.text(l,y+.043,t,fontsize=13.5,fontweight='bold',va='bottom'); fig.text(l,y+.038,s,fontsize=10,color=SOFT,va='top',linespacing=1.35)
for x in(a,m,b): x.tick_params(length=0); x.grid(True,color=GRID,lw=.8); x.set_axisbelow(True); [s.set_visible(False) for s in x.spines.values()]
# 1 sky
for o in D['orbit'].values(): a.plot(*np.array(o).T,color=BLUE,lw=1,alpha=.28,zorder=2)
p=np.array([v[0] for v in D['blind_1999'].values()]); a.scatter(*p.T,s=13,color=ORANGE,alpha=.45,lw=0,zorder=3)
t,u=np.radians(213.43),np.radians(123.43); al,ac=HU[0][0],HU[1][0]; e,n=al*np.sin(t)+ac*np.sin(u),al*np.cos(t)+ac*np.cos(u); a.add_patch(Ellipse((e,n),2*15,2*5,angle=-33.43,fc='none',ec=INK,lw=2,zorder=6)); a.plot([e],[n],'+',color=INK,ms=9,mew=2,zorder=6)
a.plot([0],[0],marker='*',ms=17,color=INK,mec='white',mew=1.2,zorder=6); a.annotate('71 Tau',(0,0),(0,-17),textcoords='offset points',va='center',ha='center')
a.annotate('Hubble, 1999',(e,n),(e+118,n-62),arrowprops=dict(arrowstyle='-',color=SOFT,lw=1),va='center',ha='left'); a.annotate('predicted for 1999\nwithout Hubble',(p[:,0].min()*.72,-108),(-128,-160),arrowprops=dict(arrowstyle='-',color=SOFT,lw=1),va='center',ha='center')
a.annotate('orbit of the companion',(150,84),(150,112),ha='center'); a.set_xlim(290,-190); a.set_ylim(-205,179); a.set_aspect('equal','box'); a.set_xlabel('East  (thousandths of an arcsecond)  West'); a.set_ylabel('South        North'); 
# 2 weight and light
w=np.array([v[0] for v in D['mass_light_no_hipparcos'].values()]); m.scatter(w[:,0],100*w[:,1],s=16,marker='^',color=PLUM,alpha=.33,lw=0,zorder=2); q=np.array([v[0] for v in D['mass_light'].values()]); m.scatter(q[:,0],100*q[:,1],s=13,color=BLUE,alpha=.42,lw=0,zorder=3)
for v,y,c,t in((q,7.25,BLUE,'with Hipparcos'),(w,6.3,PLUM,'without Hipparcos')): l,k,h=np.percentile(v[:,0],[2.5,50,97.5]); m.plot([l,h],[y,y],color=c,lw=3,solid_capstyle='butt',zorder=6); m.plot([k],[y],'o' if c==BLUE else '^',color=c,ms=9,mec='white',mew=1,zorder=7); m.text((l+h)/2,y+.2,t,ha='center',va='bottom',fontsize=10,color=c,fontweight='bold',zorder=8)
x=np.linspace(.75,1.15,60); L=light(x); m.plot(x,100*L/(1+L),color=INK,lw=2,zorder=4); y=np.linspace(1.2,2.05,60); L=2*light(y/2); m.plot(y,100*L/(1+L),color=INK,lw=2,ls=(0,(4,2)),zorder=4)
m.axhspan(5.75,8.3,color='#f6f6f6',lw=0,zorder=0); m.set_xlim(.5,2.6); m.set_xticks([.5,1,1.5,2,2.5]); m.set_ylim(0,8.1); m.set_yticks(range(6)); m.text(1.08,5.1,'one normal\nstar',ha='right',va='center'); m.text(2.1,5.1,'two equal\nstars',ha='left',va='center'); m.set_xlabel('Weight of the companion (Suns)'); m.set_ylabel('Its share of the light (%)')
# 3 velocities
R=list(csv.reader(open(H+'velocities.csv')))[1:]; z=D['gaia_zero_point'][0][0][0]
for o in D['velocity'].values(): b.plot(*np.array(o).T,color=BLUE,lw=1,alpha=.28,zorder=2)
for nm,off,c,mk,lab in(('Gaia',z,AQUA,'o','Gaia DR4 (moved by %.1f km/s, fitted)'%-z),('TRES',0,INK,'s','TRES, Torres et al. 2026')):
    v=np.array([[float(k) for k in r[1:]] for r in R if r[0].startswith(nm)]); b.errorbar(v[:,0],v[:,1]-off,yerr=v[:,2],fmt=mk,ms=6.5,color=c,mec='white',mew=.9,elinewidth=1.2,label=lab,zorder=4 if mk=='o' else 5)
def old(t,P=5200/365.25,e=.24,w=np.radians(286),T=2000+(2422211-2451545)/365.25):
    M=(2*np.pi*(t-T)/P+np.pi)%(2*np.pi)-np.pi; E=M.copy()
    for _ in range(50): E-=(E-e*np.sin(E)-M)/(1-e*np.cos(E))
    n=2*np.arctan2(np.sqrt(1+e)*np.sin(E/2),np.sqrt(1-e)*np.cos(E/2)); return 40.8+15.1*(np.cos(n+w)+e*np.cos(w))
t=np.linspace(2012,2031,300); b.plot(t,old(t),color=SOFT,lw=1.8,ls=(0,(4,2)),zorder=1,label='orbit published in 1965'); b.plot([],[],color=BLUE,lw=2,label='this orbit'); b.set_xlim(2012,2031); b.set_xticks(range(2012,2032,2)); b.set_ylabel('Velocity of 71 Tau (km/s)'); b.legend(loc='upper center',bbox_to_anchor=(.5,1.0),ncols=2,frameon=False,fontsize=10); b.set_ylim(21,71)
head(a,.02,'The orbit points at the source Hubble saw','Blue: 25 orbits that fit all data, if 71 Tau weighs 1.8 to 2.4 Suns. Orange:\n1999 place from fits without Hubble. Black: seen by Hubble (1 sigma).',.885); head(m,.59,'How heavy, with and without Hipparcos','Weight of 71 Tau left free. Bars: 95% ranges. Dots: single\nfits. Black lines: light of normal Hyades stars.',.885); head(b,.02,'The bright star moves with the orbit','Speed along the line of sight. The orbit of 1965 does not fit, whatever its phase.')
fig.savefig(H+'figure.png',dpi=120,facecolor='white'); from PIL import Image; os.makedirs(OUT,exist_ok=True); Image.open(H+'figure.png').convert('RGB').save(OUT+'/figure.webp',quality=86,method=6); os.remove(H+'figure.png')
