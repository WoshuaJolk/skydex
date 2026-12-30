import requests,io,pandas as pd,time
def q(s,t=110,maxrec=2000000):
    r=requests.post('https://tap.alerce.online/tap/sync',data=dict(REQUEST='doQuery',LANG='ADQL',FORMAT='csv',MAXREC=maxrec,QUERY=s),timeout=t)
    if r.status_code!=200 or r.text.lstrip().startswith('<'): raise RuntimeError(f'{r.status_code} {r.text[:400]}')
    return pd.read_csv(io.StringIO(r.text))
