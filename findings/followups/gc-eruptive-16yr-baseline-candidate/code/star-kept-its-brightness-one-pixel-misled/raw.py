"""Is the star that brightened by 2.3 magnitudes in Roman's summed picture bright in the single exposures, too?
Needs Python 3.9+, numpy, pyarrow and about 180 MB of public files (Roman program 1054, 8 October 2026), which it loads into ./files.
Run: python3 raw.py"""
import os, re, struct, urllib.request
import numpy as np, pyarrow.parquet as pq

BASE = 'https://stpubdata.s3.amazonaws.com/roman/public/1054/'
RA, DEC = 266.776538, -29.469831          # the star in Roman's lists; VISTA has it at 266.776618, -29.469774
KS = {'f213': 2.05, 'f184': 2.25}         # AB magnitude minus Ks for stars as red as this one (middle value of 540 to 1,235 stars, scatter about 0.2)

def load(name, part=None):
    request = urllib.request.Request(BASE + name, headers={'User-Agent': 'python-client/1.0', **({'Range': 'bytes=%d-%d' % part} if part else {})})
    return urllib.request.urlopen(request, timeout=300).read()

def entry(name):
    path = 'files/' + name
    if not os.path.exists(path):
        os.makedirs('files', exist_ok=True); data = load('L4/' + name); open(path, 'wb').write(data)
    t = pq.read_table(path, columns=['ra_psf', 'dec_psf', 'psf_flux', 'psf_flags', 'warning_flags', 'image_flags'])
    c = {k: t[k].to_numpy(zero_copy_only=False).astype(float) for k in t.column_names}
    d = np.hypot((c['ra_psf'] - RA) * np.cos(np.radians(DEC)), c['dec_psf'] - DEC) * 3600
    i = np.nanargmin(d); return d[i], 31.4 - 2.5 * np.log10(c['psf_flux'][i]), int(c['psf_flags'][i]), int(c['warning_flags'][i]), int(c['image_flags'][i])

def unpack(s):                            # one lz4 block, first four bytes: its full length
    out, i = bytearray(), 4
    while i < len(s):
        token = s[i]; i += 1; n = token >> 4
        if n == 15:
            while True:
                c = s[i]; i += 1; n += c
                if c != 255: break
        out += s[i:i + n]; i += n
        if i >= len(s): break
        back = s[i] | s[i + 1] << 8; i += 2; m = token & 15
        if m == 15:
            while True:
                c = s[i]; i += 1; m += c
                if c != 255: break
        for _ in range(m + 4): out.append(out[-back])
    return bytes(out)

def rows(name, plane, y0, y1, width):     # lines y0 to y1 of one plane of an ASDF picture, by byte ranges
    head = load(name, (0, 400000)); end = head.find(b'\n...'); tree = head[:end].decode('latin1')
    number = int(re.search(r'\n  ' + plane + r': !core/ndarray[^\n]*\n +source: (\d+)', tree)[1]); p = head.find(b'\xd3BLK', end)
    for _ in range(number + 1):
        h = head[p:p + 54] if p + 54 <= len(head) else load(name, (p, p + 53))
        start = p + 6 + struct.unpack('>H', h[4:6])[0]; allocated, used, size = struct.unpack('>QQQ', h[14:38]); p = start + allocated
    p, done, out, first = start, 0, b'', None
    while done < (y1 + 1) * width * 4 and p < start + used:
        h = load(name, (p, p + 7)); n = struct.unpack('>I', h[:4])[0]; full = struct.unpack('<I', h[4:])[0]
        if done + full > y0 * width * 4:
            first = done if first is None else first; out += unpack(load(name, (p + 4, p + 3 + n)))
        done += full; p += 4 + n
    return np.frombuffer(out[y0 * width * 4 - first:(y1 + 1) * width * 4 - first], '<f4').reshape(-1, width)

if __name__ == '__main__':
    for band, visit in (('f184', '8'), ('f213', '9')):
        names = [('sum of the exposures', 'r01054_p_v0300%s001001010_267m31x47y69_%s_cat.parquet' % (visit, band))]
        names += [('exposure ' + e, 'r010540300%s001001010_%s_%s_cat.parquet' % (visit, e, band)) for e in ('0001_wfi16', '0002_wfi17', '0003_wfi18')]
        for text, name in names:
            d, m, a, b, c = entry(name); print('%s %-22s AB %.2f, as Ks %.2f, psf_flags %d, warning_flags %d, image_flags %d, %.2f arcsec away' % (band, text, m, m - KS[band], a, b, c, d))
    picture = 'L3/r01054_p_v03009001001010_267m31x47y69_f213_coadd.asdf'
    for plane in ('data', 'weight'):
        print('sum f213,', plane, '(middle pixel: column 3329, line 1765)'); print(np.round(rows(picture, plane, 1763, 1767, 5000)[:, 3326:3332], 1))
    # the exposures count in DN per second; the last number turns that into the sum's megajansky per steradian (conversion_megajanskys in each file's head)
    for e, x, y, unit in (('0001_wfi16', 1236, 1725, 0.89656), ('0002_wfi17', 2196, 2994, 0.74684), ('0003_wfi18', 3839, 836, 0.74919)):
        print('exposure', e, 'brightest pixel of the star: %.0f' % (unit * rows('L2/r0105403009001001010_%s_f213_cal.asdf' % e, 'data', y - 3, y + 3, 4088)[:, x - 3:x + 4].max()))
