from cal import *; import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt; from PIL import Image
BG,INK,GREY,BLUE,OR='#191919','#efefef','#9c9c9c','#338ced','#e76624'; plt.rcParams.update({'font.family':['Helvetica Neue','Arial','DejaVu Sans'],'font.size':14})
q=.672; e=.99995; now=jd(2026,12,28)
def xy(dt):   # place on the shared path, dt days before (+) the closest point to the Sun, near-parabolic
    dt=np.atleast_1d(np.asarray(dt,float)); k=np.sqrt(2.959122e-4/(2*q**3)); Wm=3*k*(-dt); y=np.cbrt(Wm/2+np.sqrt(Wm*Wm/4+1)); nu=2*np.arctan(y-1/y); r=q*(1+np.tan(nu/2)**2); return r*np.cos(nu),r*np.sin(nu)
fig,(a,b)=plt.subplots(1,2,figsize=(12.4,6.6),dpi=125,width_ratios=[1,1]); fig.patch.set_facecolor(BG); T=np.linspace(-1700,1700,6001)
for ax,lim in ((a,(-12.9,2.1,-8.0,7.0)),(b,(-1.75,1.25,-1.62,1.38))):
    ax.set_facecolor(BG); ax.set_aspect('equal'); ax.set_xlim(lim[0],lim[1]); ax.set_ylim(lim[2],lim[3]); ax.axis('off'); x,y=xy(T); m=T>0; ax.plot(x[m],y[m],color=BLUE,lw=2.4,zorder=2); ax.plot(x[~m],y[~m],color='#474747',lw=2,zorder=1); ax.scatter([0],[0],s=170 if ax is b else 60,color='#fbb315',zorder=5)
th=np.linspace(0,2*np.pi,400)
a.plot(np.cos(th),np.sin(th),color='#474747',lw=1); a.plot(5.2*np.cos(th),5.2*np.sin(th),color='#383838',lw=1); b.plot(np.cos(th),np.sin(th),color='#474747',lw=1.2)
def dot(ax,d,l,off,c=BLUE,fill=True,ha='left',w='normal'):
    x,y=xy(d-now); ax.scatter(x,y,s=95,facecolor=c if fill else BG,edgecolor=c,lw=2,zorder=6); ax.annotate(l,(x[0],y[0]),xytext=off,textcoords='offset points',color=INK,fontsize=13,ha=ha,va='center',weight=w,linespacing=1.3)
for y,l in ((2028,'Jan 2028'),(2029,'Jan 2029'),(2030,'Jan 2030'),(2031,'Jan 2031')): dot(a,jd(y,1,1),l,(4,-22),fill=False,ha='left')
dot(b,jd(2026,12,8),'C/2026 W1\nbroke up',(15,12),c=OR,w='bold'); dot(b,jd(2027,1,15),'C/2026 X2\nfading',(15,-14),c=OR,w='bold')
for m,l in ((2,'mid-February'),(3,'mid-March')): dot(b,jd(2027,m,15),l,(16,-10),fill=False)
b.text(-.97,.62,"Earth's distance",color=GREY,fontsize=12.5,ha='right'); a.text(-.3,-5.85,"Jupiter's distance",color=GREY,fontsize=12.5,ha='center'); b.text(.1,-.12,'Sun',color=GREY,fontsize=12.5)
a.text(0,1.0,'The road in (labels: when a piece there would arrive)',transform=a.transAxes,color=GREY,fontsize=14); b.text(0,1.0,'Close-up around the Sun',transform=b.transAxes,color=GREY,fontsize=14)
h=[plt.Line2D([],[],marker='o',ls='',ms=9,mfc=OR,mec=OR),plt.Line2D([],[],marker='o',ls='',ms=9,mfc=BG,mec=BLUE,mew=2)]; fig.legend(h,['Pieces found so far','Where a missing piece would be on 28 December 2026'],loc='lower center',ncols=2,frameon=False,labelcolor=INK,fontsize=13.5)
fig.subplots_adjust(left=.01,right=.99,top=.94,bottom=.08,wspace=.02); fig.savefig('road.png',facecolor=BG); Image.open('road.png').convert('RGB').save('road.webp',quality=88)
