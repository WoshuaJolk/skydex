import pyarrow.dataset as ds,pyarrow.fs as fs,sys
s3=fs.S3FileSystem(anonymous=True,region='us-west-2')
for n,a,d,p in(('J1351',207.827,-55.051,10773),('J2320',350.052,65.963,3926)):
  for y in (1,11):
    q=f'nasa-irsa-wise/wise/neowiser/catalogs/p1bs_psd/healpix_k5/year{y}/neowiser-healpix_k5-year{y}.parquet/healpix_k0={p//1024}/healpix_k5={p}/'
    D=ds.dataset(q,filesystem=s3,format='parquet')
    t=D.to_table(columns=['ra','dec','scan_id','frame_num','mjd','w2mpro','qual_frame'],filter=(ds.field('dec')>d-.004)&(ds.field('dec')<d+.004)&(ds.field('ra')>a-.01)&(ds.field('ra')<a+.01)).to_pandas()
    t=t.drop_duplicates(['scan_id','frame_num']); t['n']=n; t['y']=y
    print(n,y,len(t),t.mjd.min(),t.mjd.max()); t.to_csv(f'work/{n}_{y}.csv',index=False)
