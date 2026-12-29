"""Draws figure.webp from spectra.csv and series.csv (run measure.py first)."""
import csv,os,sys
import numpy as np,matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
from PIL import Image
H=os.path.dirname(os.path.abspath(__file__)); OUT=sys.argv[1] if len(sys.argv)>1 else 'figure.webp'; Z=1.353
INK,SOFT,GRID='#191919','#666666','#ebebeb'; BLUE,ORANGE,AQUA='#257de0','#f47230','#00b894'
plt.rcParams.update({'font.size':13,'axes.edgecolor':'#bdbdbd','axes.labelcolor':SOFT,'text.color':INK,'xtick.color':SOFT,'ytick.color':SOFT,'axes.spines.top':False,'axes.spines.right':False,'axes.titlesize':14,'axes.titlelocation':'left'})
s=list(csv.DictReader(open(H+'/spectra.csv'))); num=lambda v:float(v) if v else np.nan
w=np.array([num(r['wave_vac_A']) for r in s])/(1+Z); S=list(csv.DictReader(open(H+'/series.csv')))
f=plt.figure(figsize=(9.6,9.6)); g=f.add_gridspec(2,2,height_ratios=(1.15,1),width_ratios=(1.35,1),hspace=.36,wspace=.26,left=.085,right=.975,top=.955,bottom=.092)
a=f.add_subplot(g[0,:])
def smooth(y,n=5):   # running mean of 5 bins (25 A observed)
    k=np.isfinite(y).astype(float); q=np.convolve(np.nan_to_num(y),np.ones(n),'same'); c=np.convolve(k,np.ones(n),'same'); return np.where(c>=3,q/np.maximum(c,1),np.nan)
for d,c,l,xy in(('2000-09-01','#9cc6f5','Sep 2000 (SDSS)',(3435,.26)),('2010-10-11','#5ba2ea','Oct 2010 (BOSS)',(3435,.39)),('2021-10-03','#0f4a91','Oct 2021 (DESI)',(3435,.52))):
    y=np.array([num(r['f_'+d]) for r in s]); y=y/np.nanmedian(y[(w>3150)&(w<3900)]); y=np.where((w>1640)&(w<3900),y,np.nan); a.plot(w,smooth(y),color=c,lw=2); a.text(*xy,l,color=INK,fontsize=12.5,va='center'); a.plot([xy[0]-55,xy[0]-15],[xy[1]]*2,color=c,lw=3,solid_capstyle='round')
a.set_ylim(0,1.55); a.set_xlim(1640,3900); a.grid(axis='y',color=GRID); a.set_axisbelow(True)
for lo,hi in((2250,2450),(3150,3350)): a.axvspan(lo,hi,color='#000000',alpha=.05,lw=0)
a.annotate('',(2455,.2),(3145,.2),arrowprops=dict(arrowstyle='<->',color='#999999',lw=1)); a.text(2800,.23,'break depth = step between\nthese two bands',ha='center',fontsize=12,color=SOFT,va='bottom')
a.set_xlabel('wavelength at the quasar (Å)'); a.set_ylabel('light, equal at 3150 to 3900 Å'); a.set_title('Three spectra: the drop below 3000 Å became shallower')
a=f.add_subplot(g[1,0]); L=[r for r in S if r['kind']=='light']
for b,c,l,xy in(('g',BLUE,'green (g), below the break',(1999.2,.93)),('i',ORANGE,'near infrared (i), above it',(1999.2,.80)),('W1',AQUA,'infrared (W1)',(1999.2,.67))):
    p=sorted((float(r['year']),float(r['value']),r['survey_or_set']) for r in L if r['band_or_name']==b and r['survey_or_set']!='DECam'); y=np.array([q[1] for q in p]); x=np.array([q[0] for q in p]); z=np.mean([q[1] for q in p if q[0]<2001]) if b!='W1' else y.mean()
    a.plot(x,z-y,'-',color=c,lw=1.2,alpha=.55); a.plot(x,z-y,'o',color=c,ms=6.5 if b!='W1' else 5,mec='white',mew=.9); a.plot([xy[0]+.5],[xy[1]],'o',color=c,ms=7); a.text(xy[0]+1.5,xy[1],l,fontsize=12,va='center')
a.set_ylim(-.15,1.08); a.set_xlim(1998.5,2027.6); a.grid(axis='y',color=GRID); a.set_axisbelow(True); a.set_xlabel('year'); a.set_ylabel('brighter by (magnitudes)'); a.set_title('Green light up 1.0 mag, redder light 0.1')
a=f.add_subplot(g[1,1]); v=np.array([float(r['value']) for r in S if r['kind']=='g-r change']); a.hist(v,np.arange(-.36,.361,.04),color='#c4c4c4',rwidth=.9); us=float(open(H+'/numbers.json').read().split('"J2204_change_of_g_minus_r":')[1].split(',')[0])
a.plot([us],[4],'o',color=BLUE,ms=11,mec='white',mew=1.2,zorder=5,clip_on=False); a.annotate('J2204+0031',(us,6.5),(us-.045,30),fontsize=12,ha='left',arrowprops=dict(arrowstyle='-',color='#999',lw=1,shrinkB=0)); a.text(.10,72,f'{len(v)} other\nquasars',fontsize=12,ha='left')
a.set_xlim(-.42,.42); a.grid(axis='y',color=GRID); a.set_axisbelow(True); a.set_xlabel('change of g minus r,\n2018-19 to 2024-25 (mag)'); a.set_ylabel('number of quasars'); a.set_title('Colour change')
f.savefig('fig_tmp.png',dpi=125,facecolor='white'); Image.open('fig_tmp.png').convert('RGB').save(OUT,'WEBP',quality=88,method=6); os.remove('fig_tmp.png'); print(OUT,os.path.getsize(OUT))
