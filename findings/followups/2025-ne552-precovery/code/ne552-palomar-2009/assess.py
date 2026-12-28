"""PS1 sensitivity to masks, annual omissions, night splits, aperture and stationary calibrators."""
from pan import *
V=(np.load('veto.npz') if Path('veto.npz').exists() else {k:np.loadtxt(k+'.csv',delimiter=',') for k in ['basic', 'wide']})['basic']
ap=(np.load('apertures.npz') if Path('apertures.npz').exists() else {k:np.loadtxt(k+'.csv',delimiter=',') for k in ['clearance', 'aperture']})['aperture']
x=spat.values
U=V<=3
def study(tag,sel,values,keep):
 sel=np.asarray(sel)
 z=pd.DataFrame(np.where(keep,np.clip(values,-4,4),np.nan),index=dates)[sel].groupby(level=0).mean()
 v=z[0].dropna()
 if not len(v):return
 w=z.mean().where(z.count()>=.9*len(v))
 waves=im[sel&keep[:,0]].clip(-4,4).groupby(level=0).mean()
 M=waves.mean().where(waves.count()>=.9*len(waves)).values.reshape(41,41)
 j,i=np.unravel_index(np.nanargmax(M),M.shape)
 return dict(test=tag,earliest=v.index.min(),frames=sum(sel&keep[:,0]),nights=len(v),positive=sum(v>0),mean=v.mean(),max_control=w.iloc[1:].max(),exceed=sum(w.iloc[1:]>=v.mean()),controls=w.iloc[1:].count(),east=(20-i)*.25,north=(20-j)*.25)
def go():
 allsel=dates!=''
 sets=[('all',allsel),('early',dates<'2013'),('late',dates>='2013')]+[('omit '+k,~d.date.str.startswith(k)) for k in sorted(set(d.date.str[:4]))]+[('omit '+k,dates!=k)for k in np.unique(dates)]
 rows=[]
 for tag,sel in sets:
  for name,arr,mask in [('base',x,np.isfinite(x)),('foreground',x,U),('aperture',ap,U)]:
   rec=study(tag,sel,arr,mask&np.isfinite(arr))
   if rec:rows.append(dict(method=name,**rec))
 z=pd.DataFrame(rows)
 z.to_csv('sensitivity.csv',index=False)
 print(z.head(9).round(3).to_string(index=False))
 print('Worst leave-one-date-out',z[z.test.str.len()==15].groupby('method').exceed.max())
 print('Worst leave-one-year-out',z[z.test.str.len()==9].groupby('method').exceed.max())
 # External stationary-source checks. Legacy absolute value cannot distinguish negative dips.
 good=(V[:,1:]>=6)&(V[:,1:]<=25)&np.isfinite(x[:,1:])
 faint=(V[:,1:]<1)&np.isfinite(x[:,1:])
 for label,j in [('bright controls',good),('faint controls',faint)]:
  y=x[:,1:][j]
  print(label,len(y),int(sum(y>0)),np.nanmedian(y))
 print('total baseline', (pd.read_csv('positions.csv').mjd.max()-d.loc[U[:,0],'mid'].min())/365.25)
if __name__=='__main__':go()
