"""Prepare the historical Gaia delivery batches. Save this ADQL result as parent.csv.
Use Gaia@AIP TAP (async, CSV, at least 201000 rows), retaining the source_id integers.

SELECT source_id FROM gaiadr4.gaia_source
WHERE parallax > 2 AND parallax_over_error >= 10
AND bp_rp < 1.7 AND phot_g_mean_mag < 20
AND phot_g_mean_mag + 5*LOG10(parallax) - 10 > 5.93 + 5.047*bp_rp
AND phot_g_mean_mag + 5*LOG10(parallax) - 10 >
    6*bp_rp*bp_rp*bp_rp - 21.77*bp_rp*bp_rp + 27.91*bp_rp + 0.897

Run python gaia_fetch.py parent.csv gaia to check the source list.
Appending --fetch requests the full epoch photometry from Gaia@AIP.
"""
import csv, hashlib
from pathlib import Path
import sys, os, time, urllib.request, urllib.parse, urllib.error, gzip
from concurrent.futures import ThreadPoolExecutor
TAP = 'https://gaia.aip.de/tap/async'
DD = 'https://gaia.aip.de/uws/data-delivery'

class NoRedir(urllib.request.HTTPRedirectHandler):

    def redirect_request(self, *a, **k):
        return None
op = urllib.request.build_opener(NoRedir)

def post(url, data, tries=4):
    for k in range(tries):
        try:
            r = op.open(urllib.request.Request(url, data=urllib.parse.urlencode(data).encode()), timeout=90)
            return r.headers.get('Location')
        except urllib.error.HTTPError as e:
            if e.code in (301, 302, 303):
                return e.headers.get('Location')
            err = e
        except Exception as e:
            err = e
        time.sleep(5 * (k + 1))
    raise RuntimeError(f'post failed {url}: {err}')

def get(url, tries=5, timeout=90):
    for k in range(tries):
        try:
            r = urllib.request.urlopen(urllib.request.Request(url, headers={'Accept-Encoding': 'gzip'}), timeout=timeout)
            b = r.read()
            return gzip.decompress(b) if r.headers.get('Content-Encoding') == 'gzip' else b
        except Exception as e:
            err = e
            time.sleep(4 * (k + 1))
    raise RuntimeError(f'get failed {url}: {err}')

def wait(url, maxs):
    t0 = time.time()
    d = 3
    while time.time() - t0 < maxs:
        p = get(url + '/phase').decode().strip()
        if p in ('COMPLETED', 'ERROR', 'ABORTED'):
            return p
        time.sleep(d)
        d = min(d * 1.3, 12)
    return 'TIMEOUT'

def chunk(i, ids, out):
    f = f'{out}/c{i:04d}.vot'
    if os.path.exists(f):
        return f'{i} have'
    t0 = time.time()
    for attempt in range(3):
        try:
            j = post(TAP, dict(REQUEST='doQuery', LANG='ADQL', RESPONSEFORMAT='csv', QUEUE='5m', PHASE='RUN', QUERY='SELECT source_id FROM gaiadr4.gaia_source WHERE source_id IN (' + ','.join(map(str, ids)) + ')'))
            p = wait(j, 400)
            if p != 'COMPLETED':
                raise RuntimeError('tap ' + p)
            d = post(DD, dict(job_id=j.rstrip('/').split('/')[-1], table_name='epoch_photometry'))
            post(d + '/phase', dict(PHASE='RUN'))
            p = wait(d, 900)
            if p != 'COMPLETED':
                raise RuntimeError('delivery ' + p)
            b = get(d + '/results/result', timeout=200)
            open(f + '.part', 'wb').write(b)
            os.rename(f + '.part', f)
            return f'{i} ok {len(ids)} stars {len(b) / 1000000.0:.0f} MB {time.time() - t0:.0f}s'
        except Exception as e:
            err = e
            time.sleep(8)
    return f'{i} FAILED {err}'

def batches(path):
    ids = sorted((int(row['source_id']) for row in csv.DictReader(path.open())))
    checksum = hashlib.sha256(''.join((str(x) + '\n' for x in ids)).encode()).hexdigest()
    if checksum != 'bba4ea2549f4814530b196146783300f0927726d4820bb0b6f94d3e784048c51':
        raise ValueError('Parent IDs differ from the 24 December archive. Check release, row limit and precision.')
    groups = ''.join(Path(__file__).with_name('groups.txt').read_text().split())
    if len(groups) != len(ids):
        raise ValueError('Group manifest has the wrong length.')
    for name, keys in [('lc_g18', 'gX'), ('lc_short', 'sX')] + [('rest_' + x, x) for x in 'abcdef']:
        yield ('dl_' + name, [i for i, k in zip(ids, groups) if k in keys])
if __name__ == '__main__':
    for name, ids in batches(Path(sys.argv[1])):
        print(name, len(ids), flush=True)
        if sys.argv[3:] == ['--fetch']:
            out = Path(sys.argv[2]) / name
            out.mkdir(parents=True, exist_ok=True)
            for i in range(0, len(ids), 1000):
                report = chunk(i // 1000, ids[i:i + 1000], out)
                if 'FAILED' in report:
                    raise RuntimeError(report)
                print(report, flush=True)
