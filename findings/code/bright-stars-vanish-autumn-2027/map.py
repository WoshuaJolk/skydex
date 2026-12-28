"""Map of the two autumn 2027 paths. Towns drawn as dots, so no coastline file is needed."""
import json, numpy as np, pandas as pd, geonamescache, matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt, ground; from PIL import Image
BG,INK,GREY,BLUE,OR='#191919','#efefef','#9c9c9c','#338ced','#e76624'; plt.rcParams.update({'font.family':['Helvetica Neue','Arial','DejaVu Sans'],'font.size':14})
E={(x['hip']):x for x in map(json.loads,open('events.jsonl')) if x['t']<2461700}; C=pd.DataFrame(geonamescache.GeonamesCache(min_city_population=500).get_cities().values())
X0,X1,Y0,Y1=-126,-62,7,43; C=C[C.longitude.between(X0-2,X1+2)&C.latitude.between(Y0-2,Y1+2)]; asp=1/np.cos(np.radians(26))
fig,ax=plt.subplots(figsize=(11.5,7.2),dpi=125); fig.patch.set_facecolor(BG); ax.set_facecolor(BG); ax.axis('off'); ax.set_xlim(X0,X1); ax.set_ylim(Y0,Y1); ax.set_aspect(asp)
ax.scatter(C.longitude,C.latitude,s=np.clip(C.population/60000,.25,22),color='#6b6b6b',lw=0,zorder=1)
def line(e,off):
    s,vw=np.array(e['s']),np.array(e['vw']); cr=np.cross(s,vw/np.linalg.norm(vw)); jd,la,lo,al,sa=ground.path(e['t'],e['w'],vw,s,np.array(e['u']),n=6000,shift=cr*off); g=(al>1)&(sa<-1); return la[g],lo[g]
def band(e,h,color,alpha,z):
    a,b=line(e,-h),line(e,h); ax.fill(np.r_[a[1],b[1][::-1]],np.r_[a[0],b[0][::-1]],color=color,alpha=alpha,lw=0,zorder=z)
for hip,color in ((26311,OR),(36188,BLUE)):
    e=E[hip]; band(e,e['D']/2+(2*e['sig'] if hip==26311 else 0),color,.38,2); la,lo=line(e,0); ax.plot(lo,la,color=color,lw=1.8 if hip==26311 else 1.8,zorder=3)
for n,la,lo,dx,dy,ha in (('Houston',29.76,-95.37,8,-13,'left'),('Fresno',36.75,-119.77,6,12,'left'),('Las Vegas',36.115,-115.173,8,13,'left'),('Havana',23.11,-82.37,10,8,'left'),('El Paso',31.76,-106.49,0,13,'center'),('Tucson',32.22,-110.97,-6,13,'center'),('Jacksonville',30.33,-81.66,10,10,'left')):
    ax.scatter([lo],[la],s=30,color=INK,edgecolor=BG,lw=1,zorder=5); ax.annotate(n,(lo,la),xytext=(dx,dy),textcoords='offset points',color=INK,ha=ha,va='center',fontsize=13,zorder=6)
ax.text(-96,23.7,'24 September 2027\nAlnilam, up to 0.7 s',color=INK,fontsize=14,va='center',linespacing=1.35)
ax.text(-74.5,33.6,'3 October 2027\nGomeisa\nabout 4 seconds',color=INK,fontsize=14,va='center',linespacing=1.35)
h=[plt.Line2D([],[],color=OR,lw=6,alpha=.8),plt.Line2D([],[],color=BLUE,lw=6,alpha=.8),plt.Line2D([],[],marker='o',ls='',ms=4,color='#6b6b6b')]; ax.legend(h,['Alnilam vanishes somewhere in this band','Gomeisa vanishes in this band','Towns'],loc='lower left',frameon=False,labelcolor=INK,fontsize=13)
fig.subplots_adjust(0,0,1,1); fig.savefig('map.png',facecolor=BG); Image.open('map.png').convert('RGB').save('map.webp',quality=86)
