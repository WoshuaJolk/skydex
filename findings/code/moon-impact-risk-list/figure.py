# draws the picture on the page: every asteroid with a path into the Moon, by date and odds
import os,csv,datetime as dt,numpy as np,matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt; from PIL import Image
H0=os.path.dirname(os.path.abspath(__file__)); R=list(csv.DictReader(open(H0+'/moon_risk_list.csv')))
yr=lambda s:(lambda d:d.year+(d.timetuple().tm_yday-1)/365.25)(dt.datetime.strptime(s[:10],'%Y-%m-%d'))
x=np.array([yr(r['possible_moon_strike_utc']) for r in R]); y=np.array([float(r['one_in']) for r in R]); s=np.array([float(r['size_m_albedo_0.14']) for r in R]); n=[r['asteroid'] for r in R]
BG,INK,GREY,BLUE,OR='#191919','#efefef','#9c9c9c','#338ced','#e76624'; plt.rcParams.update({'font.family':['Helvetica Neue','Arial','DejaVu Sans'],'font.size':15})
fig,ax=plt.subplots(figsize=(11.5,6.9),dpi=125); fig.patch.set_facecolor(BG); ax.set_facecolor(BG); area=lambda m:22+9.5*np.asarray(m)
k=np.array([a=='2008 JL3' for a in n]); o=np.argsort(-s)
for i in o: ax.scatter(x[i],y[i],s=area(s[i]),color=OR if k[i] else BLUE,edgecolor=BG,lw=1.5,zorder=5 if k[i] else 3)
ax.set_yscale('log'); ax.set_ylim(1.35e6,1.9e3); ax.set_xlim(2024.5,2102.5); ax.set_yticks([1e6,1e5,1e4]); ax.set_yticklabels(['1 in 1,000,000','1 in 100,000','1 in 10,000']); ax.minorticks_off(); ax.set_xticks(range(2030,2101,10))
def lab(name,l1,l2,dx,dy,ha='left',c=INK,w='normal'):
    i=n.index(name); ax.annotate(l1+('\n'+l2 if l2 else ''),(x[i],y[i]),xytext=(dx,dy),textcoords='offset points',ha=ha,va='center',color=c,fontsize=14,weight=w,linespacing=1.3)
lab('2008 JL3','2008 JL3: 30 April 2027','30 metres, 1 in 25,000',4,-38,w='bold')
lab('2023 VP3','2023 VP3, November 2044','',12,0); lab('2019 EH1','2019 EH1','leap day 2032',12,0); lab('2020 WA1','2020 WA1, 2048','',12,-2); lab('2024 DB1','2024 DB1','78 metres, 2052',18,0); lab('2020 CW','2020 CW, 2029','',10,0)
for q in ('top','right','left'): ax.spines[q].set_visible(False)
ax.spines['bottom'].set_color('#474747'); ax.tick_params(colors=GREY,length=0); ax.grid(axis='y',color='#303030',lw=1); ax.set_axisbelow(True); ax.set_ylabel('Chance of hitting the Moon (higher = likelier)',color=GREY); ax.set_xlabel('Year of the possible strike',color=GREY)
for m,l in ((5,'5 m'),(30,'30 m'),(75,'75 m')): ax.scatter([],[],s=area(m),color=BLUE,label=l)
g=ax.legend(loc='upper right',ncols=3,frameon=False,labelcolor=GREY,title='Rough size',handletextpad=.5,columnspacing=1.6); g.get_title().set_color(GREY)
fig.tight_layout(); fig.savefig(H0+'/list.png',facecolor=BG); Image.open(H0+'/list.png').convert('RGB').save(H0+'/list.webp',quality=88)
