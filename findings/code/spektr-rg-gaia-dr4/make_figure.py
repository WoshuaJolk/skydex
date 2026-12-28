"""Draws the figure of the page from sky_mapper.csv, windows.csv, residuals.csv and numbers.json (run measure.py first).
Run: uv run --with numpy,matplotlib,pillow python make_figure.py figure.webp"""
import csv,json,sys,io,numpy as np,matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt; from PIL import Image
INK,GREY,BLUE,ORANGE='#191919','#666666','#257de0','#f47230'; plt.rcParams.update({'font.size':12,'text.color':INK,'axes.labelcolor':INK,'xtick.color':GREY,'ytick.color':GREY,'axes.edgecolor':'#bbbbbb','font.family':'DejaVu Sans'})
N=json.load(open('numbers.json')); T,O='118823292496298812','78716315179741407'
f=plt.figure(figsize=(9.6,10.6),facecolor='white'); g0=f.add_gridspec(3,1,height_ratios=[1.75,2.5,2.0],hspace=.38,left=.10,right=.965,top=.915,bottom=.06); g1=g0[0].subgridspec(2,1,hspace=.42); gs=[g1[0],g1[1],g0[1],g0[2]]
sm=list(csv.DictReader(open('sky_mapper.csv')))
for i,(c,t) in enumerate(((T,'16 September 2019: a second source follows the star by 1.47 arcsec'),(O,'Another pass, scan angle within 2 degrees: the second source is not there'))):
    r=[q for q in sm if q['crossing']==c]; x=np.array([float(q['along_mas']) for q in r]).reshape(20,3)[:,0]; im=np.array([float(q['electrons']) for q in r]).reshape(20,3); a=f.add_subplot(gs[i]); star=x[im[:,1].argmax()]; h=235.7
    a.imshow(im.T,cmap='Greys',vmin=0,vmax=600,extent=[(x[0]-h/2)/1000,(x[-1]+h/2)/1000,2.5,-.5],aspect='auto',interpolation='nearest'); a.set_xlim(-2.35,2.35); a.set_yticks([]); a.set_title(t,loc='left',fontsize=12.5); [s.set_visible(False) for s in a.spines.values()]
    if i==0: a.add_patch(plt.Rectangle(((x[im[:,2].argmax()]-h/2-60)/1000,1.42),.36,1.04,fill=False,ec=ORANGE,lw=2.4,clip_on=False)); a.set_xticklabels([])
    else: a.set_xlabel('arcsec along the scan, from the star'); a.xaxis.labelpad=1
a=f.add_subplot(gs[2]); w=list(csv.DictReader(open('windows.csv'))); D=['AF%d'%k for k in range(2,9)]
for k in D:
    q=[r for r in w if r['crossing']==T and r['detector']==k]; x=np.array([float(r['sample_place_mas']) for r in q])/1000; t=float(q[0]['mid_exposure_s']); a.bar(t,x[-1]-x[0]+.059,bottom=x[0]-.0295,width=3.6,color='#e8e8e8',zorder=0); a.text(t,-.53,k,ha='center',va='top',fontsize=10.5,color=GREY)
t=np.array([0,42.]); a.plot(t,[N['start_mas']/1000]*2,ls=(0,(5,3)),color=GREY,lw=2); a.plot(t,(N['start_mas']+N['predicted_speed_along_mas_s']*t)/1000,color=BLUE,lw=2)
t8=39.1; a.errorbar([0,t8],[N['start_mas']/1000,N['place_in_AF8_mas']/1000],yerr=[[.012,(N['place_in_AF8_mas']-N['place_range'][0])/1000],[.012,(N['place_range'][1]-N['place_in_AF8_mas'])/1000]],fmt='o',ms=9,color=ORANGE,mec='white',mew=1.5,zorder=5)
a.text(31,1.52,'a source that stands still',color=INK,fontsize=11.5,ha='center'); a.text(20.5,1.02,"Spektr-RG's predicted motion, 31.9 mas/s",color=INK,fontsize=11.5); a.annotate('measured',(t8,.23),(36.9,.60),fontsize=11.5,ha='center',arrowprops=dict(arrowstyle='-',color=GREY)); a.annotate('sky mapper',(0,1.45),(1.6,1.12),fontsize=11.5,arrowprops=dict(arrowstyle='-',color=GREY)); a.text(8.15,.46,"grey: sky read out for the star in each detector",fontsize=10.5,color=GREY,va='center')
a.set_xlim(-1.5,42); a.set_ylim(-.68,1.72); a.set_xlabel('seconds after the sky mapper'); a.set_ylabel('arcsec from the star'); a.set_title('The second source drifts towards the star at the predicted speed',loc='left',fontsize=12.5); [a.spines[s].set_visible(False) for s in('top','right')]
a=f.add_subplot(gs[3]); r=list(csv.DictReader(open('residuals.csv')))
for k in D:
    q=[z for z in r if z['detector']==k]; x=np.array([float(z['mas_from_star']) for z in q])/1000; y=np.array([float(z['electrons_minus_star_model']) for z in q]); e=np.array([float(z['error']) for z in q])
    if k!='AF8': a.plot(x,y,'o-',ms=3.5,lw=1.2,color='#b5b5b5',zorder=1)
    else: a.errorbar(x,y,yerr=e,fmt='o',ms=8,color=ORANGE,mec='white',mew=1.2,zorder=4); m=np.array([float(z['moving_source_model']) for z in q]); a.plot(x,m,color=BLUE,lw=2,zorder=3)
a.axhline(0,color='#cccccc',lw=1,zorder=0); a.set_xlabel('arcsec along the scan, from the star'); a.set_ylabel('electrons left over'); a.set_title('Light left after removing the star: detector AF8 (orange) against AF2 to AF7 (grey)',loc='left',fontsize=12.5); a.text(-.36,102,'blue: a source moving at the measured speed',fontsize=11.5); [a.spines[s].set_visible(False) for s in('top','right')]
f.text(.10,.965,'One crossing of the star Gaia DR4 6026563935010959232, field of view 2',fontsize=14,weight='bold'); b=io.BytesIO(); f.savefig(b,dpi=125,facecolor='white'); Image.open(b).convert('RGB').save(sys.argv[1],'WEBP',quality=86,method=6)
