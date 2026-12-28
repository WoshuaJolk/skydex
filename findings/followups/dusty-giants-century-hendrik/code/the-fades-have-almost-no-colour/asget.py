import requests,time,sys,pandas as pd,io
B='https://asassn-v3.ifa.hawaii.edu/v3/stars/'
for g in sys.argv[1:]:
    for k in range(3):
        r=requests.get(B+'gaia/dr3/'+g,timeout=40)
        if r.status_code in(429,503):time.sleep(float(r.headers.get('Retry-After',10)));continue
        break
    try:m=r.json()['matches']
    except Exception:print(g,r.status_code,r.text[:200]);continue
    if not m:print(g,'no match');continue
    s=m[0]['star_id'];time.sleep(1);t=requests.get(B+f'{s}/lc?format=csv',timeout=60).text;d=pd.read_csv(io.StringIO(t),comment='#');d.to_csv(f'asn_{g}.csv',index=False);q=d[(d.quality==0)&(d.detected==1)];print(g,s,len(d),len(q),q.groupby('band').mag.agg(['median','std','size']).round(3).to_dict('index'),d.bjd.min(),d.bjd.max(),flush=True);time.sleep(1)
