"""Blink real NIRCam science stamps and stack signed intra-ramp data."""
from ramp import *
from scipy.ndimage import gaussian_filter,map_coordinates
from PIL import Image,ImageDraw,ImageFont
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.colors import LinearSegmentedColormap
from matplotlib.font_manager import findfont,FontProperties
def cmap(a):
    u=np.array([0,.23,.50,.77,1.0])
    v=np.array([[3,8,18],[22,41,61],[71,121,153],[182,211,220],[253,252,231]])
    return np.dstack([np.interp(a,u,p)for p in v.T]).astype('uint8')
out=Path(sys.argv[1]) if len(sys.argv)>1 else Path('figures')
out.mkdir(exist_ok=True)
q=pd.read_csv('ramp.csv')
def transform(r):
    p=np.load('cal/'+r.obs_id+'.npz');h=fits.Header.fromstring(p['header'].item(),sep='\n')
    W=WCS(h);k=json.load(open('cal/'+r.obs_id+'.json'))
    pos=W.all_world2pix(np.array([[r.ra,r.de],[r.ra+.05/3600./np.cos(np.radians(r.de)),r.de],[r.ra,r.de+.05/3600.]]),0)
    J=(pos[1:]-pos[0]).T/.05
    x=pos[0]-[k['x1'],k['y1']]+J@[r.d_e,r.d_n]
    return p,J,x
def blur(a,w):
    b=gaussian_filter(np.nan_to_num(a,nan=0.),w)
    b/=np.maximum(gaussian_filter(np.isfinite(a).astype(float),w),.01)
    return b
def blink():
    z=q.iloc[:12];ra,de=z.ra.mean(),z.de.mean()
    size=460;span=2.32
    north,east=(.5-np.mgrid[:size,:size]/(size-1))*span
    frames=[]
    for r in z.itertuples():
        p,J,x=transform(r);a=p['im'].astype(float)
        a[(p['dq']!=0)|~np.isfinite(a)]=np.nan
        a-=np.nanmedian(a);b=blur(a,.86);b/=smad(b)
        e=(r.ra-ra)*np.cos(np.radians(de))*3600;n=(r.de-de)*3600
        xy=J@np.array([east-e,north-n]).reshape(2,-1)+x[:,None]
        v=map_coordinates(b,xy[::-1],order=1).reshape(size,size)
        f=Image.fromarray(cmap(np.arcsinh(np.maximum(v+1.4,0)/5.)/1.32))
        m=ImageDraw.Draw(f)
        cx=round((.5-e/span)*(size-1));cy=round((.5-n/span)*(size-1))
        for sign in [-1,1]:
            m.line((cx+sign*25,cy,cx+sign*43,cy),fill='#ffc47a',width=3)
        frames.append(f)
    for Q in [65,52,38,27,18]:
        name=out/'webb.webp'
        frames[0].save(name,save_all=True,append_images=frames[1:],duration=[360]*11+[850],quality=Q,method=6,loop=0)
        if name.stat().st_size<148000:break
    print(name,name.stat().st_size,Q)
def reads():
    Z=[]
    yy,xx=np.mgrid[-8.:8.:.1,-8.:8.:.1]
    for r in q.itertuples():
        p,J,x=transform(r);a=np.load('raw/'+r.obs_id+'.npz')['cube'].astype(float)
        vec=np.array([r.vr,r.vd]);vec/=np.linalg.norm(vec)
        R=np.stack([vec,[-vec[1],vec[0]]],axis=1)
        xy=(J@R)@np.array([xx,yy]).reshape(2,-1)*.031+x[:,None]
        rows=[]
        for b in [a[2]-a[0],a[5]-a[3],a[5]-a[3]-a[2]+a[0]]:
            b[(p['dq']!=0)|~np.isfinite(p['im'])]=np.nan
            b-=np.nanmedian(b,axis=0);b-=np.nanmedian(b,axis=1)[:,None]
            u=blur(np.clip(b/smad(b),-6,6),.52)
            rows.append(map_coordinates(u,xy[::-1],order=1).reshape(xx.shape))
        Z.append(rows)
    C=np.mean(Z,axis=0);lim=np.percentile(C[:2],99.99);D=max(abs(C[2].min()),C[2].max())
    bg='#081321';fig=plt.figure(figsize=(6,6),facecolor=bg)
    cm=LinearSegmentedColormap.from_list('res',['#f3a565',bg,'#7de4ff'])
    fig.text(.055,.915,'Inside a single Webb exposure',size=18,color='white',weight=600)
    fig.text(.055,.861,'24 aligned exposures   /   Motion points right  →',size=11,color='#b6d1df')
    for i,(name,b) in enumerate(zip(['Early','Late','Late − early'],C)):
        ax=fig.add_axes([.055+i*.305,.54,.28,.28]);ax.set_axis_off()
        if i==2:ax.imshow(b,cmap=cm,vmin=-D,vmax=D)
        else:ax.imshow(cmap((b+.13)/(lim+.13)))
        ax.set_title(name,color='white',pad=4,fontsize=11)
        ax.plot([79.5]*2,[0,16],color='#ffcc8b',lw=1)
        ax.plot([79.5]*2,[143,159],color='#ffcc8b',lw=1)
    ax=fig.add_axes([.13,.13,.78,.31],facecolor=bg)
    v=pd.read_csv('all-scores.csv').along
    ax.hist(v.iloc[1:],np.arange(-4.5,5,.28),color='#5399bb')
    ax.axvline(v.iloc[0],color='#ffc47a',lw=2)
    ax.text(9.05,1240,'Track  9.50',ha='right',color='#ffc47a',fontsize=13)
    ax.text(9.05,820,'16,964 shifted paths',ha='right',color='#a0d7ed',fontsize=10)
    ax.set_xlabel('Motion score in raw detector reads',fontsize=11,color='white')
    ax.set_xlim(-4.9,10.4);ax.tick_params(colors='#b6d1df');ax.spines[:].set_visible(False)
    for k in ['bottom','left']:ax.spines[k].set_visible(True);ax.spines[k].set_color('#496b86')
    fig.savefig(out/'reads.webp',dpi=160,pil_kwargs={'quality':86})
blink();reads()
