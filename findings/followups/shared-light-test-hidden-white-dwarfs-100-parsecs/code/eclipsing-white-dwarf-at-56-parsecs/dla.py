# ASAS-SN light curves, one at a time, within the published limits for users without an account (30 a minute, 500 a day)
import requests,csv,json,os,time,re
A='https://asassn-v3.ifa.hawaii.edu/v3/stars/'; N=[0]
def get(u,**p):
    for _ in range(6):
        time.sleep(2.3); N[0]+=1; r=requests.get(A+u,params=p,timeout=90)
        if r.status_code==200: return r
        if 'daily_quota' in r.text: raise SystemExit('daily limit reached')
        time.sleep(float(r.headers.get('Retry-After',10)))
    return None
if __name__=='__main__':
    first=re.findall(r'^(\d{17,19}) ',open('entry.txt').read(),re.M); P={r['source_id']:float(r['period']) for r in csv.DictReader(open('nss.csv'))}; G={r['source_id']:r for r in csv.DictReader(open('gs.csv'))}; J=json.load(open('ids.json')) if os.path.exists('ids.json') else {}
    L=first+sorted((s for s in G if s not in first and s in P and float(G[s]['phot_g_mean_mag'])>8.5),key=P.get)
    for s in L:
        if os.path.exists(f'lc/{s}.csv') or s in J: continue
        r=G[s]; a=get('cone',ra=r['ra'],dec=r['dec'],r=12); R=a.json()['rows'] if a else []
        if R:
            q=min(R,key=lambda x:x['sep_arcsec']); t=get(f"{q['star_id']}/lc",format='csv')
            if t: open(f'lc/{s}.csv','w').write(t.text)
            J[s]=q['star_id']
        elif a: J[s]=0
        json.dump(J,open('ids.json','w')); print(s,J.get(s),N[0],flush=True)
        if N[0]>330: break
