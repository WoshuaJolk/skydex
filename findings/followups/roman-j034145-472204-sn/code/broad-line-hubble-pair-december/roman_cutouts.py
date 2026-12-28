"""Step 1. Cut-outs (24 arcsec to each side) from the public calibrated Roman exposures, read with byte ranges instead of whole files.
Usage: roman_cutouts.py OUTDIR EXPOSURE [EXPOSURE ...]; the names are in the first column of roman_flux.csv. November files come from the public bucket, December files from MAST.
Needs numpy, asdf, lz4 and the packages that read the Roman sky solution (gwcs, astropy, roman-datamodels)."""
import io, os, re, struct, sys, time, urllib.error, urllib.request, warnings
import asdf
import lz4.block
import numpy as np

warnings.simplefilter('ignore')
RA, DEC, H, CHUNK = 55.530365, -47.202647, 220, 4*1024*1024
UA = {'User-Agent': 'generic-astro-client/1.0'}


class NoRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, *a):
        return None


class Remote:
    def __init__(self, name):
        if name.startswith('r0108906'):          # MAST answers with a signed address, which must be used without the ':443'
            self.url = 'https://mast.stsci.edu/api/v0.1/Download/file?uri=mast:ROMAN/product/%s_cal.asdf' % name
            try:
                urllib.request.build_opener(NoRedirect).open(urllib.request.Request(self.url, headers=UA), timeout=90)
            except urllib.error.HTTPError as e:
                self.url = e.headers['Location'].replace(':443/', '/')
        else:
            self.url = 'https://stpubdata.s3.amazonaws.com/roman/public/1089/L2/%s_cal.asdf' % name
        r = urllib.request.urlopen(urllib.request.Request(self.url, headers={**UA, 'Range': 'bytes=0-0'}), timeout=90)
        self.url, self.size = r.geturl(), int(r.headers['Content-Range'].split('/')[1])
        n = 250000
        while True:
            h = self.get(0, n - 1)
            i = h.find(b'\n...\n')
            if i > 0:
                break
            n *= 3
        self.head = h[:i + 5].decode('latin1')
        t = self.get(self.size - 8192, self.size - 1)
        self.off = [int(v) for v in re.findall(rb'\d+', t[t.rfind(b'#ASDF BLOCK INDEX'):].split(b'---')[-1])]

    def get(self, a, b):
        for k in range(5):
            try:
                return urllib.request.urlopen(urllib.request.Request(self.url, headers={**UA, 'Range': f'bytes={a}-{b}'}), timeout=120).read()
            except Exception as e:
                err = e
                time.sleep(2*(k + 1))
        raise err

    def rows(self, key, r0, r1, nx=4088):        # rows r0 to r1-1 of one array, reading only the compressed chunks that hold them
        m = re.search(r'\n  %s: !core/ndarray[^\n]*\n((?:    [^\n]*\n)+)' % key, self.head).group(1)
        o = self.off[int(re.search(r'source: (\d+)', m).group(1))]
        dt = np.dtype(re.search(r'datatype: (\w+)', m).group(1)).newbyteorder('<')
        h = self.get(o, o + 53)
        a, c = o + 6 + struct.unpack('>H', h[4:6])[0], h[10:14].rstrip(b'\0')
        b0, b1 = r0*nx*dt.itemsize, r1*nx*dt.itemsize
        if c == b'':
            return np.frombuffer(self.get(a + b0, a + b1 - 1), dt).reshape(r1 - r0, nx)
        k0, out = b0//CHUNK, []
        for k in range((b1 - 1)//CHUNK + 1):
            n = struct.unpack('>I', self.get(a, a + 3))[0]
            if k >= k0:
                out.append(lz4.block.decompress(self.get(a + 4, a + 3 + n)))
            a += 4 + n
        return np.frombuffer(b''.join(out)[b0 - k0*CHUNK:b1 - k0*CHUNK], dt).reshape(r1 - r0, nx)


for name in sys.argv[2:]:
    f = Remote(name)
    k = int(re.search(r'\n  data: !core/ndarray[^\n]*\n    source: (\d+)', f.head).group(1))
    meta = asdf.open(io.BytesIO(f.get(0, f.off[k] - 1)), lazy_load=False, ignore_unrecognized_tag=True)['roman']['meta']
    x, y = (float(np.ravel(v)[0]) for v in meta['wcs'].invert(RA, DEC))
    i, j = int(round(y)), int(round(x))
    r0, r1, c0, c1 = max(i - H, 0), min(i + H + 1, 4088), max(j - H, 0), min(j + H + 1, 4088)
    data, dq = (f.rows(q, r0, r1)[:, c0:c1] for q in ('data', 'dq'))
    gy, gx = np.mgrid[r0:r1:20, c0:c1:20]
    ra, de = meta['wcs'](gx.astype(float), gy.astype(float))
    ph = meta['photometry']
    np.savez_compressed(os.path.join(sys.argv[1], name + '.npz'), data=np.array(data), dq=np.array(dq), r0=r0, c0=c0, gx=gx, gy=gy, ra=ra, dec=de,
                        njy=float(ph['conversion_megajanskys'])*float(ph['pixel_area'])*1e15, start=str(meta['exposure']['start_time']), pa=float(meta['wcsinfo']['roll_ref']))
    print(name, 'object at column %.1f, row %.1f' % (x, y), flush=True)
