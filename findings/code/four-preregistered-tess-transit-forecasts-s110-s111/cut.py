import urllib.request, urllib.parse, urllib.error, sys, os, time
out = sys.argv[1]
jobs = [(143901397,126.35358,-21.57741,110),(143901397,126.35358,-21.57741,111),(152439533,75.568853,-12.899676,110),(97797589,107.452503,-33.849945,110)]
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
