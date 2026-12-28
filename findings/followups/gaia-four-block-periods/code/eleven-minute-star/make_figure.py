"""Draws the figure from the tables here and numbers.json (run check.py first). Needs numpy, matplotlib, pillow. Usage: python make_figure.py OUTPUT.webp"""
import csv,json,os,sys,numpy as np,matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt; from PIL import Image
out=os.path.abspath(sys.argv[1] if len(sys.argv)>1 else 'figure.webp'); os.chdir(os.path.dirname(os.path.abspath(__file__))); N=json.load(open('numbers.json')); rows=lambda p:list(csv.DictReader(open(p)))
INK,SOFT,GRID='#191919','#666666','#e6e6e6'; COL={'Gaia G':'#257de0','ZTF g':'#00b894','ZTF r':'#f47230'}; NAME={'Gaia G':'Gaia','ZTF g':'ZTF green','ZTF r':'ZTF red'}; plt.rcParams.update({'font.family':'DejaVu Sans','font.size':11,'text.color':INK,'axes.labelcolor':INK,'xtick.color':SOFT,'ytick.color':SOFT,'axes.edgecolor':'#bbbbbb','axes.linewidth':.8,'axes.spines.top':False,'axes.spines.right':False,'axes.titlesize':12.5,'axes.titleweight':'bold','axes.titlelocation':'left'})
f=1/N['period_days']; t0=N['brightest_bjd_tdb']-2457000; fig,ax=plt.subplots(2,2,figsize=(12.4,9.6),dpi=125)
def fold(t,y,e,n=10):
    p=((t-t0)*f)%1; o=[]
    for k in range(n): s=(p>=k/n)&(p<(k+1)/n); w=e[s]**-2; o.append(((k+.5)/n,(w@y[s])/w.sum(),max(w.sum()**-.5,np.std(y[s])/np.sqrt(s.sum()))))
    return np.array(o).T
a=ax[0,0]; g=[r for r in rows('gaia.csv') if r['star']=='target']; S={'Gaia G':(np.array([float(r['bjd_tdb_minus_2457000']) for r in g]),np.array([float(r['flux_over_median'])-1 for r in g]),np.array([float(r['error']) for r in g]))}
for b in 'gr': q=[r for r in rows('ztf.csv') if r['band']==b]; m=np.array([float(r['mag']) for r in q]); y=10**(-.4*(m-np.median(m)))-1; S['ZTF '+b]=(np.array([float(r['bjd_tdb_minus_2457000']) for r in q]),y,np.array([float(r['error']) for r in q])/1.0857)
x=np.linspace(0,2,300)
for i,(k,(t,y,e)) in enumerate(S.items()):
    c=-9*i; p,v,s=fold(t,y,e); A,_,ph,_=N[k+' half swing %, phase']; ph0=(ph-(N['brightest_bjd_tdb']-2458800)*f)%1; mean=np.average(y,weights=e**-2); a.axhline(c,color=GRID,lw=.8,zorder=0); a.plot(x,c+A*np.cos(2*np.pi*(x-ph0)),color=COL[k],lw=2)
    for d in (0,1): a.errorbar(p+d,c+100*(v-mean),100*s,fmt='o',ms=6.5,color=COL[k],mec='white',mew=1,elinewidth=1.4,zorder=3)
    a.text(2.04,c,NAME[k],va='center',color=INK,fontsize=11)
a.set_xticks([0,.5,1,1.5,2]); a.set(xlim=(0,2),ylim=(-23.5,5.5),xlabel='cycles of 11.0115 minutes',title='One wave in three light curves'); a.set_yticks([-20.5,-18,-15.5,-11.5,-9,-6.5,-2.5,0,2.5]); a.set_yticklabels(['−2.5','0','2.5']*3); a.set_ylabel('brightness, % from the average')
a=ax[0,1]; a.axhline(0,color='#999999',lw=1)
for k in COL: q=np.array([r[1:] for r in N['late by, s'] if r[0]==k]); a.errorbar(q[:,0],q[:,1],q[:,2],fmt='o',ms=7.5,color=COL[k],mec='white',mew=1,elinewidth=1.5,label=NAME[k],zorder=3)
a.set(xlim=(2014.5,2026),ylim=(-110,110),ylabel='crest late by (seconds)',title='The clock has not moved'); a.grid(axis='y',color=GRID,lw=.8); a.set_axisbelow(True); a.legend(frameon=False,loc='upper left',ncol=3,fontsize=10.5,handletextpad=.2,columnspacing=1.2); a.set_xticks(range(2015,2027,2))
a=ax[1,0]; nb=[(1.63,.84,19.65,'G 19.7'),(-2.16,-.53,18.98,'G 19.0'),(1.79,2.16,20.16,'G 20.2'),(.03,-3.0,20.48,'G 20.5')]
for q in nb: a.scatter(q[0],q[1],s=130*10**(-.25*(q[2]-19)),color='#9a9a9a',zorder=2); a.annotate(q[3],(q[0],q[1]),xytext=(9,6),textcoords='offset points',color=SOFT,fontsize=10.5)
o=N['varying light, offset mas']; a.scatter(0,0,s=130*10**(-.25*(18.12-19)),color='#cfe0f7',zorder=2,ec='#257de0',lw=1.2); a.plot(o[0]/1000,o[2]/1000,'+',color=INK,ms=11,mew=1.6,zorder=4); a.annotate('the varying light:\nwithin %.0f thousandths\nof an arcsecond of the star'%N['limit 99.7 %, mas'],(o[0]/1000,o[2]/1000),xytext=(-3.3,1.55),color=INK,fontsize=10.5,arrowprops=dict(arrowstyle='-',color='#999999',shrinkB=7),va='center')
a.set(xlim=(3.7,-3.7),ylim=(-3.7,3.7),xlabel='arcseconds east of the star',ylabel='arcseconds north',title='It comes from this star, not a neighbour'); a.set_aspect('equal','box'); a.texts[-1].set_position((-.75,1.95)); a.texts[-1].set_ha('left')
a=ax[1,1]; q=rows('colours_field.csv'); ug,gr,tg=(np.array([float(r[k]) for r in q]) for k in('u_minus_g','g_minus_r','target')); a.scatter(gr[tg==0],ug[tg==0],s=13,color='#b3b3b3',lw=0); M=rows('models.csv')
def track(T,m,emax): r=[x for x in M if float(x['teff_K'])==T and float(x['metals'])==m and float(x['ebv'])<=emax+.001]; return np.array([(float(x['sdss_g'])-float(x['sdss_r']),float(x['vphas_u'])-float(x['sdss_g']),float(x['ebv'])) for x in r]).T
h=track(25000,0,.9); a.plot(h[0],h[1],color='#257de0',lw=2); c=track(6250,-2.5,.9); a.plot(c[0],c[1],color='#f47230',lw=2)
for z,co in ((h,'#257de0'),(c,'#f47230')): a.plot(z[0][0],z[1][0],'o',color=co,ms=8,mec='white',mew=1)
a.plot(gr[tg==1],ug[tg==1],'*',color=INK,ms=17,mec='white',mew=1,zorder=5); a.annotate('this star',(gr[tg==1][0],ug[tg==1][0]),xytext=(13,-4),textcoords='offset points',fontsize=11.5,fontweight='bold')
a.annotate('25,000 K,\nmore dust to the right',(h[0][6],h[1][6]),xytext=(12,8),textcoords='offset points',fontsize=10.5,color=INK,va='center'); a.annotate('6,250 K,\nno dust',(c[0][0],c[1][0]),xytext=(-9,2),textcoords='offset points',ha='right',va='center',fontsize=10.5); a.text(1.42,1.05,'%d other stars\nin the same field'%(tg==0).sum(),fontsize=10.5,color=SOFT)
a.set(xlim=(-.62,2.05),ylim=(3.2,-.55),xlabel='g − r (redder to the right)',ylabel='u − g (bluer upward)',title='Bluer than everything around it')
fig.tight_layout(h_pad=2.2,w_pad=2.5); fig.savefig(out[:-5]+'.png',facecolor='white'); im=Image.open(out[:-5]+'.png').convert('RGB'); q=88
while True:
    im.save(out,quality=q,method=6)
    if os.path.getsize(out)<145000 or q<40: break
    q-=6
os.remove(out[:-5]+'.png'); print(out,im.size,os.path.getsize(out),q)
