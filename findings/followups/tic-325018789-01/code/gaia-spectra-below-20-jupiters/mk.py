import pandas as pd,numpy as np
x=pd.read_csv('src.csv',dtype={'id':str});x.loc[x.name=='tic-311464712-01','T0']=2460210.0563
m=np.interp(x.teff,[4000,4400,4830,5270,5500,5770,6000],[.62,.70,.77,.87,.95,1.0,1.08])
pd.DataFrame(dict(name=x.name,id=x.id,set='D',P=x.P.astype(float),T0=x.T0-2457000,teff=x.teff,mass=m.round(3),mag=x.g,lim=np.nan,grade='',Ktrue=0.)).to_csv('all.csv',index=False)
