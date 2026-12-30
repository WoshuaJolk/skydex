import urllib.request, urllib.parse, urllib.error, sys, os, time
out = sys.argv[1]
jobs = [(65973133,108.7884,-26.6317,110),(65973133,108.7884,-26.6317,111),(66979777,88.6825,-10.8397,110),(49773023,96.1107,-25.7293,110),(50099421,111.999,-15.9325,110),(458191673,159.5073,-55.5566,111),(286763141,150.3492,-38.8401,111)]
NR = type('NR', (urllib.request.HTTPRedirectHandler,), {'redirect_request': lambda *a, **k: None})
for tic, ra, dec, s in jobs:
    dst = os.path.join(out, f'tic{tic}_s{s}_cut.zip')
    if os.path.exists(dst): continue
    for k in range(4):
        try:
            q = urllib.parse.urlencode({'ra': ra, 'dec': dec, 'x': 11, 'y': 11, 'units': 'px', 'sector': s}).encode()
            try:
                urllib.request.build_opener(NR).open(urllib.request.Request('https://mast.stsci.edu/tesscut/api/v0.1/astrocut', data=q, method='POST'), timeout=900); loc = None
            except urllib.error.HTTPError as e:
                loc = e.headers['Location'] if e.code in (301, 302, 303) else None
                if not loc: raise
            urllib.request.urlretrieve(loc, dst + '.part'); os.replace(dst + '.part', dst); print('got', dst, os.path.getsize(dst), flush=True); break
        except Exception as e:
            print('retry', tic, s, e, flush=True); time.sleep(20 * (k + 1))
