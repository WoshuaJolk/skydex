import requests
from concurrent.futures import ThreadPoolExecutor
F='''tess2020266004630-s0030-0000000423667418-0195 tess2018263035959-s0003-0000000423667418-0123 tess2021175071901-s0040-0000000459189437-0211 tess2021364111932-s0047-0000000459189437-0218 tess2019198215352-s0014-0000000459189437-0150 tess2022164095748-s0053-0000000459189437-0226 tess2019357164649-s0020-0000000459189437-0165 tess2020160202036-s0026-0000000459189437-0188'''.split()
U=[('J0037' if '423667418' in f else 'J0925',int(f.split('-s')[1][:4]),f'mast:TESS/product/{f}-s_lc.fits') for f in F]+[('J0925',s,f'mast:HLSP/tess-spoc/s00{s}/target/0000/0004/5918/9437/hlsp_tess-spoc_tess_phot_0000000459189437-s00{s}_tess_v1_lc.fits') for s in(60,73,74)]
def g(a):
    r=requests.get('https://mast.stsci.edu/api/v0.1/Download/file',params={'uri':a[2]},timeout=80); open(f'sp/{a[0]}_{a[1]}.fits','wb').write(r.content); return a[0],a[1],len(r.content)
with ThreadPoolExecutor(11) as p: print(list(p.map(g,U)))
