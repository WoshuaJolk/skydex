"""Build catalog.csv from three public sources. Usage and links in README.md."""
import argparse
import csv
from pathlib import Path
import re
import sys


def normalized(label):
    return re.sub(r'^([A-Z]+)0+(?=\d)', r'\1', label)


def build(directory):
    lines = (directory / 'Surv.txt').read_text(encoding='utf-16').splitlines()
    sep = next(i for i, line in enumerate(lines) if line.startswith('-----'))
    spans = [m.span() for m in re.finditer('-+', lines[sep])]
    names = [lines[sep - 1][a:b].strip() for a, b in spans]
    with (directory / 'parent.csv').open(newline='', encoding='utf-8') as f:
        parent = {r['plateID']: r for r in csv.DictReader(f)}
    log = {}
    for line in (directory / 'vi114.tsv').read_text().splitlines():
        fields = [s.strip() for s in line.split('\t')]
        if fields[0].isdigit():
            label = normalized(fields[2])
            if label in log:
                raise ValueError('Multiple catalogue entries for ' + fields[2])
            log[label] = fields[3]
    seen = set()
    for line in lines[sep + 1:]:
        r = {k: line[a:b].strip() for k, (a, b) in zip(names, spans)}
        if not r['Survey'].startswith('POSSII-') or 'Oschin' not in r['telescope']:
            continue
        pid, label = r['plateID'], r['plateLabel']
        orig = parent[pid]
        listed = r['UTobservation'].rstrip('.')
        if orig['plateLabel'] != label or orig['listed_UT'][:16] != listed[:16] or pid in seen:
            raise ValueError('Check survey revision or duplicate for ' + label)
        seen.add(pid)
        # Exclude the placeholder group even when VI/114 has a low-precision epoch.
        obs = '' if listed.startswith('1952-08-22T05:53') else log[normalized(label)]
        yield dict(plate=label, plate_id=pid, region=r['Region'], survey=r['Survey'],
                   dss_raw=listed, vi114_ObsY=obs, parent_start_ut=orig['corrected_UT'],
                   parent_status=orig['status'])
    if seen != set(parent):
        raise ValueError('The two plate lists differ')


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('directory', type=Path)
    data = list(build(parser.parse_args().directory))
    writer = csv.DictWriter(sys.stdout, fieldnames=list(data[0]), lineterminator='\n')
    writer.writeheader()
    writer.writerows(data)
