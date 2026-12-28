"""Star list: the targets and the controls with a predicted speed above 12 km/s"""
import pandas as pd
t=pd.read_csv('targ.csv',dtype={'source_id':str,'flags':str});p=pd.read_csv('pool.csv',dtype={'source_id':str,'flags':str});p=p[p.Kp>12];t['set']='target';p['set']='control'
a=pd.concat([t,p]).drop_duplicates('source_id');a['id']=a.source_id;a.to_csv('all.csv',index=False)
