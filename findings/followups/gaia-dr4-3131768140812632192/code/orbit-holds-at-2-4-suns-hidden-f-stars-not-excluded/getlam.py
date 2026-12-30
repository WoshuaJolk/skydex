"""LAMOST spectra of the target and of stars on the same spectrograph with a similar colour and a good Gaia speed."""
import csv,requests,os
from concurrent.futures import ThreadPoolExecutor
G={r['source_id']:r for r in csv.DictReader(open('plate_g.csv'))};os.makedirs('lam',exist_ok=True);L=[]
for l in open('plate.tsv'):
    p=[x.strip() for x in l.split('\t')]
    if len(p)==10 and p[0].isdigit() and int(p[0])//1000==44514 and p[8]=='STAR' and p[9] in G:
        g=G[p[9]]
        if g['bp_rp'] and .9<float(g["bp_rp"])<2.8 and float(g['radial_velocity_error'])<3 and float(p[5] or 0)>50 and float(p[4] or 0)>8:L.append((p[0],g['radial_velocity'],g['radial_velocity_error'],g['bp_rp'],p[4]))
L.sort(key=lambda x:-float(x[4]));L=L[:60];csv.writer(open('sister.csv','w')).writerows([('obsid','rv','erv','bp_rp','snrg')]+L)
def get(o):
    r=requests.get(f'https://www.lamost.org/dr7/v2.0/spectrum/fits/{o}',timeout=60);open(f'lam/{o}.fits.gz','wb').write(r.content);return r.content[:2]==b'\x1f\x8b'
with ThreadPoolExecutor(5) as t:print(len(L),sum(t.map(get,['44514156']+[l[0] for l in L])))
