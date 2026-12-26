"""make_figure.py OUT.webp : the figure, from the tables in this folder. uv run --with numpy,matplotlib,pillow python make_figure.py figure.webp"""
import csv,os,sys,io,numpy as np,matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt; from PIL import Image
H=os.path.dirname(os.path.abspath(__file__)); num=lambda x: float(x) if x not in ('','nan') else np.nan
def table(f): r=list(csv.reader(open(os.path.join(H,f)))); return r[0],r[1:]
n,r=table('spectra.csv'); A=np.array([[num(x) for x in q] for q in r]); S={k:A[:,i] for i,k in enumerate(n)}; W=S['wavelength']
n,r=table('asteroid_light.csv'); L=np.array([[float(x) for x in q] for q in r]).T
BLUE,ORANGE,INK,SOFT,GREY,LINE='#257de0','#f47230','#191919','#666666','#9a9a9a','#dcdcdc'
plt.rcParams.update({'font.size':11,'font.family':'DejaVu Sans','axes.edgecolor':GREY,'axes.linewidth':.8,'xtick.color':SOFT,'ytick.color':SOFT,'axes.labelcolor':SOFT,'text.color':INK,'axes.spines.top':False,'axes.spines.right':False})
fig,ax=plt.subplots(3,2,figsize=(12,11.5),gridspec_kw=dict(height_ratios=[1,1,.8],hspace=.52,wspace=.14,left=.06,right=.98,top=.955,bottom=.06)); g=ax[2,0].get_gridspec(); [a.remove() for a in ax[2]]; low=fig.add_subplot(g[2,:])
def smooth(y,v,k=7): o=np.isfinite(y)&(v>0); c=np.ones(k); s=np.convolve(np.where(o,y*v,0),c,'same'); w=np.convolve(np.where(o,v,0),c,'same'); return np.where(o&(w>0),s/np.where(w>0,w,1),np.nan)
def panel(a,k,name,pub,true,z,lines,top,lo=3870):
    v=S['weight_'+k]; m=(W>lo)&(W<9250)&~((W>5570)&(W<5590)); one=np.ones(len(W)); a.plot(W[m],smooth(S['published_'+k],one)[m],c=GREY,lw=1); a.plot(W[m],smooth(S['without_'+k],v)[m],c=BLUE,lw=1.1); a.set_ylim(-.35,top); a.set_xlim(3820,9250)
    for l,t in lines: a.axvline(l*(1+z),color=INK,lw=.7,ls=(0,(2,3)),ymax=.9); a.text(l*(1+z),-.35+(top+.35)*.91,t,ha='center',va='bottom',fontsize=9,color=SOFT)
    a.set_title(name,loc='left',fontsize=11.5,fontweight='bold',pad=24); a.text(0,1.03,'published: '+pub,transform=a.transAxes,color=SOFT,fontsize=10.5); a.text(.464,1.03,'without the asteroid: '+true,transform=a.transAxes,color=INK,fontsize=10.5); a.plot([-.034,-.014],[1.055,1.055],transform=a.transAxes,c=GREY,lw=3,clip_on=False); a.plot([.43,.45],[1.055,1.055],transform=a.transAxes,c=BLUE,lw=3,clip_on=False)
panel(ax[0,0],'3647','3647-56219-0802, asteroid (41768) 2000 VB37','quasar, z 5.707','galaxy, z 0.741',.741,((3951,'Ca'),(5176,'Mg')),6.2,4010)
panel(ax[0,1],'8757','8757-58428-0293, asteroid (12421) Zhenya','F8 star','galaxy, z 0.662',.662,((3951,'Ca'),(4304,'CH'),(5176,'Mg')),3.9)
panel(ax[1,0],'7607','7607-56902-0448, asteroid (104581) 2000 GA82','F8 star','quasar, z 1.624',1.624,((1549,'C IV'),(1909,'C III]'),(2798,'Mg II')),3.6)
a=ax[1,1]; m=(L[0]>3900)&(L[0]<9150); a.plot(L[0][m],L[1][m],c=ORANGE,lw=1.1); a.plot(L[0][m],L[2][m]-5,c=INK,lw=.9); a.set_xlim(3820,9250); a.set_ylim(0,29); a.set_title('Extra light in the asteroid exposure, 3647-56219-0802',loc='left',fontsize=11.5,fontweight='bold',pad=24); a.text(7150,21.7,'extra light',fontsize=10.5); a.text(4900,12.2,'sunlight, drawn 5 lower',fontsize=10.5)
for q in (ax[0,0],ax[1,0]): q.set_ylabel('flux (1e-17 erg/s/cm²/Å)',fontsize=10)
for q in (ax[1,0],ax[1,1],ax[0,0],ax[0,1]): q.grid(axis='y',color=LINE,lw=.6); q.set_axisbelow(True)
for q in (ax[1,0],ax[1,1]): q.set_xlabel('wavelength (Å)',fontsize=10)
_,p=table('passes.csv'); hp,_=table('passes.csv'); hc,c=table('controls.csv'); P=[dict(zip(hp,x)) for x in p]; C=[dict(zip(hc,x)) for x in c]; rows=[]
for s in ('BOSS/eBOSS','SDSS-I/II'):
    q=[x for x in P if x['survey']==s]; rows+=[(s,'asteroid predicted, brighter and closer',[x for x in q if x['sample']=='core'],1),(s,'asteroid predicted, fainter or farther',[x for x in q if x['sample']!='core'],1)]+[(s,t,[x for x in C if x['survey']==s and x['control']==k],0) for k,t in (('shifted sky','same asteroids, sky shifted'),('no asteroid','exposures with no asteroid'))]
y=0; ticks=[]; names=[]
for i,(s,t,q,real) in enumerate(rows):
    if i%4==0: y+=.35*(i>0); low.text(-.6,y,s,ha='right',va='center',fontsize=10.5,fontweight='bold'); y+=1
    k=sum(x['detected']=='yes' for x in q); low.barh(y,100*k/len(q),height=.68,color=ORANGE if real else GREY); low.text(100*k/len(q)+1,y,f'{k:,} of {len(q):,}',va='center',fontsize=10.5); ticks.append(y); names.append(t)
    y+=1
low.set_yticks(ticks,names,fontsize=10.5,color=INK); low.invert_yaxis(); low.tick_params(axis='y',length=0); low.set_xlim(0,101); low.set_xlabel('share with extra light by our rule (%)',fontsize=10); low.set_title('How often the extra light is found',loc='left',fontsize=11.5,fontweight='bold'); low.grid(axis='x',color=LINE,lw=.6); low.set_axisbelow(True); b=low.get_position(); low.set_position([.285,b.y0,.695,b.height])
f=io.BytesIO(); fig.savefig(f,dpi=110,facecolor='white'); Image.open(f).convert('RGB').save(sys.argv[1],'WEBP',quality=82,method=6); print(os.path.getsize(sys.argv[1])//1000,'KB')
