"""Fetches all public CORALIE speeds of HD 71251 from the ESO Science Archive and writes spectra.csv.

Only the first 86 kB of every reduced spectrum are read: the file header holds the speed that ESO's
reduction (pipeline espdr 3.6.0) measured, its error and the shape of the mean spectral line.
Usage: python3 make_speeds.py [output file]
"""
import csv, io, os, re, sys, time, urllib.parse, urllib.request
from concurrent.futures import ThreadPoolExecutor

HERE = os.path.dirname(os.path.abspath(__file__))
AGENT = {'User-Agent': 'python-research'}
QUERY = "SELECT dp_id, target_name, t_min, snr FROM ivoa.ObsCore WHERE obs_collection = 'CORALIE' AND target_name = 'HD71251'"


def read(url, **header):
    for attempt in range(5):
        try:
            return urllib.request.urlopen(urllib.request.Request(url, headers=dict(AGENT, **header)), timeout=90).read(86400 if header else -1)
        except Exception as problem:
            error = problem; time.sleep(3 * (attempt + 1))
    raise error


def header(block):
    cards = {}
    for i in range(0, len(block) - 79, 80):
        card = block[i:i + 80].decode('latin1')
        found = re.match(r"(?:HIERARCH )?([A-Z0-9 _\-]+?)\s*=\s*('(?:[^']|'')*'|[^/]*)", card)
        if found: cards.setdefault(found.group(1).strip(), found.group(2).strip().strip("'").strip())
    return cards


def spectrum(row):
    h = header(read('https://dataportal.eso.org/dataPortal/file/' + row['dp_id'], Range='bytes=0-86399'))
    value = lambda key, factor=1.: float(h['ESO QC ' + key]) * factor
    return [row['dp_id'], '%.5f' % value('BJD'), '%.2f' % value('CCF RV', 1000), '%.2f' % value('CCF RV ERROR', 1000), '%.1f' % value('CCF FWHM', 1000),
            '%.3f' % value('CCF CONTRAST'), '%.2f' % value('CCF BIS SPAN', 1000), h['ESO QC CCF MASK'], '%.0f' % float(row['snr'])]


if __name__ == '__main__':
    url = 'https://archive.eso.org/tap_obs/sync?' + urllib.parse.urlencode(dict(REQUEST='doQuery', LANG='ADQL', FORMAT='csv', MAXREC=5000, QUERY=QUERY))
    rows = list(csv.DictReader(io.StringIO(read(url).decode())))
    with ThreadPoolExecutor(4) as pool: table = sorted(pool.map(spectrum, rows), key=lambda r: float(r[1]))
    with open(sys.argv[1] if len(sys.argv) > 1 else os.path.join(HERE, 'spectra.csv'), 'w', newline='') as f:
        w = csv.writer(f, lineterminator='\n'); w.writerow('file bjd_tdb speed_ms error_ms line_width_ms line_contrast bisector_ms mask signal_to_noise'.split()); w.writerows(table)
    print(len(table), 'spectra')
