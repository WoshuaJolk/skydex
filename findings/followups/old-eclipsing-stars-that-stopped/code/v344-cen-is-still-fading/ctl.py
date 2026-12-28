import requests,time,io,pandas as pd,os
B='https://asassn-v3.ifa.hawaii.edu/v3/stars/'
def get(u):
    for k in range(6):
        r=requests.get(u,timeout=60)
        if r.status_code!=429:return r
        time.sleep(float(r.headers.get('Retry-After',15)))
    return r
for l in open('ctl3.txt'):
    n,g,p,d=l.strip().split(',');f=f'ctl/{n.replace(" ","_")}.csv'
    if os.path.exists(f):continue
    m=get(B+'gaia/dr3/'+g).json().get('matches');time.sleep(1.5)
    if not m:print(n,'none',flush=True);continue
    t=get(B+f"{m[0]['star_id']}/lc?format=csv").text;x=pd.read_csv(io.StringIO(t),comment='#')
    if 'quality' in x:x.to_csv(f,index=False);print(n,len(x),flush=True)
    time.sleep(1.5)
