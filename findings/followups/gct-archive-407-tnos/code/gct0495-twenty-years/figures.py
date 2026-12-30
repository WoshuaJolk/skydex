"""Plot calibrated image samples, north up and east left. Run from this directory."""
from PIL import Image,ImageDraw,ImageFont
import pandas as pd,numpy as np
from pathlib import Path
out=Path('../../assets')/Path.cwd().name
out.mkdir(parents=True,exist_ok=True)
def font(size,bold=False):
 return ImageFont.truetype('DejaVuSans'+('-Bold' if bold else '')+'.ttf',size)
w=726;h=366
data=[np.loadtxt(file,delimiter=',').reshape(2,121,121) for file in sorted(Path('.').glob('c4d*.csv'))]
frames=[]
for j in range(2):
 img=Image.new('RGB',(w,2*h+3),'#26394d')
 for k,arr in enumerate(data):
  a=arr[j,30:91,:]
  t=np.clip((np.arcsinh(a/3)+.72)/3.1,0,1)
  rgb=np.stack([np.interp(t,[0,.21,.53,.82,1],c) for c in ([1,16,94,200,255],[4,23,123,223,255],[12,38,155,241,253])],axis=-1)
  field=Image.fromarray(rgb.astype('uint8')).resize((w,h),Image.Resampling.BICUBIC)
  d=ImageDraw.Draw(field,'RGBA')
  for i in [-1,1]:
   d.line((w//2+32*i,h//2,w//2+52*i,h//2),fill='#ffcd76',width=3)
  d.rounded_rectangle((14,13,254 if j else 246,50),radius=9,fill=(3,7,16,208))
  tag=['03 Jan 2020    DECam','24 Oct 2020    DECam'][k] if not j else 'Pan-STARRS1    r stack'
  d.text((25,31),tag,font=font(18,True),anchor='lm',fill='#fafafa')
  if k==1:
   d.line((w-169,h-29,w-33,h-29),fill='#eaeff5',width=3)
   d.text((w-101,h-50),'5″',anchor='mm',fill='white',font=font(20),stroke_width=2,stroke_fill='#0c1925')
  img.paste(field,(0,k*(h+3)))
 frames.append(img)
for q in [86,82,78,72,66]:
 name=out/'blink.webp'
 frames[0].save(name,save_all=True,append_images=frames[1:],duration=[1450,1000],loop=0,quality=q,method=6)
 if name.stat().st_size<150*1024:break
assert name.stat().st_size<150*1024
a=pd.read_csv('held.csv').query('weight == 0.3 and held').set_index(['train','test'])
import matplotlib.pyplot as plt
fig,ax=plt.subplots(figsize=(10.6,6.05),dpi=150)
dark='#0c1522';wh='#f8faff';dim='#adbed3';gold='#ffca73';mint='#66e4ce'
fig.patch.set_facecolor(dark);ax.set_facecolor(dark)
fig.subplots_adjust(left=.26,right=.923,top=.71,bottom=.23)
fig.text(.06,.888,'GCT0495   /   Predicting the omitted positions',color=wh,size=20,weight='bold')
fig.text(.06,.821,'Largest angular error on each date, in arcseconds',color=dim,size=14)
for x in np.arange(0,3.01,.5):ax.axvline(x,c='#26364b',lw=.9,zorder=0)
for y,(day,lab) in enumerate([('itf','Subaru   Dec 2024'),('2020-10-24','DECam   Oct 2020'),('2020-01-03','DECam   Jan 2020')]):
 b=a.loc[('parent',day),'max'];c=a.loc[('parent+decam' if day=='itf' else 'parent+itf',day),'max']
 ax.text(-.075,y,lab,ha='right',va='center',color=wh,size=12.4)
 ax.plot([b,c],[y,y],lw=2.5,c='#657690')
 for r,col in [(b,gold),(c,mint)]:
  ax.scatter([r],[y],s=115,color=col,zorder=3)
  ax.text(r,y+.16,'%.2f″'%r,ha='center',color=col,size=13,weight='bold')
ax.set_xlim(-.01,3.03);ax.set_ylim(-.43,2.55);ax.set_yticks([])
ax.tick_params(axis='x',colors=dim,labelsize=11,length=0,pad=8)
for b in ax.spines.values():b.set_visible(False)
fig.text(.06,.09,'●   CFHT alone',color=gold,size=12.7,weight='bold')
fig.text(.288,.09,'●   CFHT plus the other telescope',color=mint,size=12.7,weight='bold')
fig.text(.06,.031,'The Subaru positions guided image selection. These tests share that selection.',color=dim,size=10.5)
fig.savefig(out/'residuals.webp',format='webp',pil_kwargs={'quality':90})
