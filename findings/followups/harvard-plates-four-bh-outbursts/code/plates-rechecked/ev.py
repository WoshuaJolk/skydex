import pandas as pd
EV={'QZVul':('1925-08-15','1925-11-05'),'J0637':('1940-01-15','1940-03-31'),'GUMus':('1923-03-10','1923-05-20'),'MMVel':('1902-05-01','1902-07-10')}
if __name__=='__main__':
    for k,(a,b) in EV.items():
        e=pd.read_csv(f'tables/exps_{k}.csv'); e=e.sort_values('expdate'); m=(e.expdate>=a)&(e.expdate<=b)&(e.wcssource=='imwcs')
        print(k,'all',len(e),'imwcs',(e.wcssource=='imwcs').sum(),'window',((e.expdate>=a)&(e.expdate<=b)).sum(),'window imwcs',m.sum())
        d=e[m].copy(); d['plate']=d.series+d.platenum.astype(str).str.zfill(5)
        print(d[['plate','solnum','expnum','class','exptime','expdate','centerdist','edgedist','limMagApass','limMagAtlas','medianColortermApass']].to_string(index=False))
