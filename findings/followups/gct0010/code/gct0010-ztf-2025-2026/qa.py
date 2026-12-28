import pandas as pd,numpy as np
from astropy.io import fits
from scipy.ndimage import gaussian_filter
from pathlib import Path
q=pd.read_csv('points.csv')
qa=[]
for r in q.itertuples():
 f=Path('ztf')/('D'+str(r.filefracday)+'.fits')
 with fits.open(f) as h:
  z=next(x for x in h if x.data is not None)
  data=z.data
  a=data.astype(float);med=np.nanmedian(a)
  p=np.nanpercentile(a,[1,16,50,84,99])
  sm=gaussian_filter(np.nan_to_num(a),r.seeing/2.355)
  v=1.4826*np.nanmedian(abs(sm-np.nanmedian(sm)))
  qc=dict(date=r.date,st=r.s,median=p[2],lo=p[0],hi=p[-1],std=(p[3]-p[1])/2,mad=1.4826*np.nanmedian(abs(a-med)),smooth=v,frac=np.mean(a==med),unique=len(np.unique(a)),span=np.ptp(p),pct=np.nanmedian(abs(np.diff(a))),stored=z.header.get('BITPIX'),unit=z.header.get('BUNIT'),info=z.header.get('INFObits',0),zero=z.header.get('MAGZP'),sky=z.header.get('SCIINPSTD'),frame=z.header.get('OBSMJD'))
  qa.append(qc)
d=pd.DataFrame(qa)
d.to_csv('quality.csv',index=False)
print(d[d.date.str.startswith('2026')][['date','st','median','lo','hi','std','mad','smooth','frac','unique','pct']].round(2).to_string(index=False))
print(d.groupby(d.date.str[:4]).agg(mad=('mad','median'),minmad=('mad','min'),minuniq=('unique','min'),med_frac=('frac','median'),max_frac=('frac','max')))
