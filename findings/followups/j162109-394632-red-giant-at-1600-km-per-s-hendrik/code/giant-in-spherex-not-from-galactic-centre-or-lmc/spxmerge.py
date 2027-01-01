import os
import pandas as pd,glob
O=os.environ.get('DATA','data')+'/spx/'; f=sorted(glob.glob(O+'phot_[0-9].csv')); d=pd.concat([pd.read_csv(x) for x in f]); d.to_csv(O+'phot.csv',index=False); print(len(f),d.file.nunique(),d.groupby('star').size().to_dict())
