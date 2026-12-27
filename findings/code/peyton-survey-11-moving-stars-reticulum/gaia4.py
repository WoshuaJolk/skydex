"""Peyton Survey, round eleven: Gaia DR4 sources of the field, from ESA's archive, circle by circle (asynchronous TAP jobs).
usage: gaia4.py CENTERS.pkl RADIUS OUT.pkl THREADS"""
import sys,io,time,re,pickle,urllib.request,urllib.parse,pandas as pd,concurrent.futures as cf
U='https://gea.esac.esa.int/tap-server/tap/async'
def op(u,d=None,to=120):
    with urllib.request.urlopen(urllib.request.Request(u,data=d),timeout=to) as h: return h.geturl(),h.read()
def one(c):
    Q=f"SELECT source_id,ra,dec,parallax,parallax_error,pmra,pmdec,pmra_error,pmdec_error,ruwe,phot_g_mean_mag,bp_rp FROM gaiadr4.gaia_source WHERE 1=CONTAINS(POINT('ICRS',ra,dec),CIRCLE('ICRS',{c[0]:.5f},{c[1]:.5f},{R}))"; er=''
    for n in range(4):
        try:
            u,b=op(U,urllib.parse.urlencode(dict(REQUEST='doQuery',LANG='ADQL',FORMAT='csv',PHASE='RUN',QUERY=Q)).encode()); m=re.search(rb'<uws:jobId>(?:<!\[CDATA\[)?([^<\]]+)',b); j=m.group(1).decode() if m else u.rstrip('/').split('/')[-1]; t0=time.time(); p=''
            while time.time()-t0<200:
                time.sleep(2.5); p=op(f'{U}/{j}/phase')[1].decode().strip()
                if p in ('COMPLETED','ERROR','ABORTED'): break
            if p=='COMPLETED': return c,pd.read_csv(io.BytesIO(op(f'{U}/{j}/results/result',to=300)[1])),''
            er=p+' '+op(f'{U}/{j}/error')[1][:200].decode('utf8','replace')
        except Exception as e: er=repr(e)[:200]
        time.sleep(3+3*n)
    return c,None,er
if __name__=='__main__':
    C=pickle.load(open(sys.argv[1],'rb')); R=float(sys.argv[2]); t=time.time(); L=[]; F=[]
    with cf.ThreadPoolExecutor(int(sys.argv[4])) as ex:
        for n,(c,d,e) in enumerate(ex.map(one,C)):
            if d is None: F.append((c,e))
            else: L.append(d)
            if n%5==4: print(n+1,'of',len(C),sum(map(len,L)),'rows',round(time.time()-t),'s failed',len(F),F[-1:],flush=True)
    A=pd.concat(L,ignore_index=True).drop_duplicates('source_id').reset_index(drop=True); A.to_pickle(sys.argv[3]); print('DONE',len(A),'failed',len(F),F[:2],round(time.time()-t),'s',flush=True)
