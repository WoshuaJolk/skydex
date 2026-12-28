from orbit import *
from sampleps import run
import warnings
warnings.filterwarnings('ignore')
from forecast import s,full
p=pd.read_csv('jobs.csv')
m=[json.loads(str(np.load('warps/'+i+'.npz')['row'])) if Path('warps',i+'.npz').is_file() else {} for i in p.shortname]
p['mid']=[i.get('mid') for i in m];p['exposure']=[i.get('exp') for i in m];p['sha256']=[i.get('sha') for i in m]
t=p.mid.fillna(p.mjd).values
p['ra_both'],p['dec_both']=ang(predict(s,t,'F51'))
p['ra_w'],p['dec_w']=ang(predict(full,t,'F51'))
p['date']=Time(t,format='mjd').isot.astype(str)
p['date']=p['date'].str[:10]
d,S,T=run(p)
d=d.rename(columns={'w84':'all_fit'})
d.to_csv('scores.csv',index=False);S.to_csv('spatial.csv',index=False,float_format='%.7g');T.to_csv('maps.csv',index=False,float_format='%.6g')
print(d.status.value_counts());print(d[d.status=='usable'][['date','filter','on','aperture']].round(2).to_string(index=False))
