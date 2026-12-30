from summary import *
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
fig,axes=plt.subplots(1,2,figsize=(11.6,6.45),facecolor='#0d1a2b')
fig.subplots_adjust(left=.036,right=.965,bottom=.148,top=.90,wspace=.074)
n,b,w=next(t for t in images() if t[0]=='LSi')
p,X,Y=grid(b,w)
C=centre('rotation',3);P=centre('peak');k=np.median(stars(b,w),axis=0)[:2]
X-=k[0]+C[0];Y-=k[1]+C[1]
for i,(ax,r) in enumerate(zip(axes,[14,2.4])):
 ax.set_facecolor('#0d1a2b')
 m=(abs(X)<r+.6)&(abs(Y)<r+.6)
 def cut(x):return x[np.ix_(m.any(1),m.any(0))]
 u,v,z=map(cut,(X,Y,b))
 a=np.arcsinh(z/(.045 if not i else .5))
 ax.imshow(a,extent=[u[0,0]+p/2,u[0,-1]-p/2,v[0,0]-p/2,v[-1,0]+p/2],origin='lower',cmap='bone',vmin=-.4 if not i else 0,vmax=4.15 if not i else 2.45,interpolation='bicubic')
 ax.set(xlim=(r,-r),ylim=(-r,r));ax.axis('off')
 ax.set_title(['PGC 192362    /    Legacy Surveys i band','Inner 4.8″    /    Same image enlarged'][i],loc='left',color='white',pad=12,size=14)
 if i==0:
  ax.add_patch(plt.Rectangle((-2.4,-2.4),4.8,4.8,edgecolor='#00ead2',facecolor='none',lw=1.5))
 else:
  ax.plot([0,(radio-C)[0]],[0,(radio-C)[1]],ls=':',color='white',lw=1.6)
  for c,title,xy,color,marker in [(C,'Optical centre',(-1.12,.92),'#00f3e5','o'),(radio,'Radio peak',(1.92,-1.65),'#ffbd54','+'),(P,'Optical peak',(1.99,.56),'#ff82ab','x')]:
   dx,dy=c-C
   ax.scatter(dx,dy,s=126,marker=marker,linewidth=4,color='#10203b' if marker!='o' else 'none',edgecolors='#10203b',zorder=4)
   ax.scatter(dx,dy,s=126,marker=marker,linewidth=2,color=color if marker!='o' else 'none',edgecolors=color,zorder=5)
   ax.annotate(title,(dx,dy),xytext=xy,fontsize=11,color=color,bbox=dict(boxstyle='round,pad=.3',fc='#0d1a2b',ec='none'),arrowprops=dict(arrowstyle='-',color='#14233c',lw=2,shrinkB=10))
  ax.text(-.2,-.67,'1.1″',color='white',size=13,bbox=dict(boxstyle='round,pad=.2',fc='#0d1a2b',ec='none'))
 x0=-r*.87; y0=-r*.86;length=[5,1][i]
 ax.plot([x0,x0+length],[y0,y0],color='white',lw=2);ax.text(x0+length*.5,y0+r*.06,f'{length}″',ha='center',color='white',size=11)
fig.text(.036,.058,'North up  ·  East left      |      Optical centre from eight images      |      Radio position from ATCA, January 2003, 4.8 GHz',color='#bfd4e6',size=11)
fig.savefig('positions.png',dpi=155);fig.savefig('small.png',dpi=75)
