from analysis import *
import warnings
warnings.simplefilter('ignore')
from PIL import Image, ImageDraw
from scipy.ndimage import gaussian_filter
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
out=Path(os.environ.get('D','figures'));out.mkdir(exist_ok=True)
def cmap(a):
 cols=np.array([[4,8,15],[24,43,69],[84,148,178],[171,215,228],[255,242,211]])
 return np.dstack([np.interp(a,np.arange(5)/4.,c)for c in cols.T]).astype('uint8')
def display(r,cen,span=7.2):
 n=400
 with fits.open(path(r))as h:
    w=WCS(h[1].header);x,y=r.x,r.y
    i,j=max(int(x)-100,0),max(int(y)-100,0)
    f=h[1].data[j:int(y)+100,i:int(x)+100].astype(float)
    f-=np.nanmedian(f);f=gaussian_filter(np.nan_to_num(f),.86)
    sd=np.nanmedian(abs(f))*1.482602
 v,u=(.5-np.mgrid[0:n,0:n]/(n-1))*span
 sc=np.array([3600*np.cos(np.radians(cen[1])),3600])
 xy=w.all_world2pix((np.column_stack([u.ravel(),v.ravel()])+[r.de,r.dn])/sc+cen,0)-[i,j]
 img=map_coordinates(f,xy[:,::-1].T,order=1,cval=np.nan).reshape(n,n)/sd
 point=([r.pra,r.pde]-np.array(cen))*sc
 tick=(n-1)*(.5-point/span)
 return img,tick
def save():
 stacks=[];frames=[]
 for yr in ['15','17']:
    d=pd.read_csv('data'+yr+'.csv')
    stamps=[]
    for r in d.itertuples():
        a,k=display(r,[r.pra,r.pde],7.2);stamps.append(a)
        if yr=='17':
            img,(x,y)=display(r,[d.pra.mean(),d.pde.mean()])
            f=Image.fromarray(cmap((img+1.65)/6.3));m=ImageDraw.Draw(f)
            for sign in [-1,1]:m.line((x,y+sign*36,x,y+sign*50),fill='#ffbd77',width=3)
            frames.append(f)
    stacks.append(cmap((np.nanmean(stamps,axis=0)+1.)/5.))
 frames[0].save(out/'blink.webp',save_all=True,append_images=frames[1:],duration=[520]*4+[950],quality=85,method=6,loop=0)
 bg='#081321';fig=plt.figure(figsize=(6,6),facecolor=bg)
 fig.text(.055,.935,'GCT0394 at the predicted positions',color='white',size=16,weight=600)
 for i,label in enumerate(['20 May 2015   /   VR','17 May 2017   /   Y']):
    ax=fig.add_axes([.055+i*.456,.433,.428,.428])
    ax.imshow(stacks[i]);ax.set_axis_off();ax.set_title(label,color='white',size=11,pad=5)
 for i,(label,c) in enumerate([('Published arc','#82cce0'),('With 2014','#ffbd77')]):
    k=['later','joint'][i]
    ax=fig.add_axes([.22,.267-i*.125,.69,.106],facecolor=bg)
    x=.5*(pd.read_csv('rank15-'+k+'.csv').forward+pd.read_csv('rank17-'+k+'.csv').forward)
    ax.hist(x[1:],np.arange(-4.8,5,.2),color='#5488a2')
    ax.axvline(x[0],color=c,lw=2);ax.text(x[0]+.12,28,f'{x[0]:.2f}',color=c,size=10)
    ax.set_xlim(-4.7,4.7);ax.set_yticks([]);ax.spines[:].set_visible(False)
    ax.text(-.035,.38,label,ha='right',transform=ax.transAxes,color='white',size=9)
    if not i:ax.set_xticks([])
    else:ax.tick_params(colors='#b6d1df');ax.set_xlabel('Two-night score against 366 shifted tracks',color='white',fontsize=10)
 fig.savefig(out/'scores.webp',dpi=154,pil_kwargs=dict(quality=87))
if __name__=='__main__':save()
