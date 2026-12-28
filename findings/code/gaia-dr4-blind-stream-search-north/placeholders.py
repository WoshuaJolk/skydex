"""Which paths in the stream list galstreams have a distance of 1 kiloparsec at every point, by our reading a stand-in for "not given"? Python 3 only.
usage: python placeholders.py FOLDER     FOLDER = galstreams/tracks of the package (github.com/cmateu/galstreams), or any folder with its files track.*.ecsv and track.*.summary.ecsv
On 28 December 2026 (version 1.2) it was all 85 paths from Ibata and others 2024. 9 of them hold exactly 1.0, 76 a number like 1.0000000000000002, so a test for "== 1" misses these.
For 68 of the 85 the list's own mark (InfoFlags, second digit) says that a distance is there, for 17 that none is. We found no note that explains the number."""
import csv,glob,os,sys
from statistics import median
rows=lambda p:list(csv.DictReader(l for l in open(p) if not l.startswith('#')))
if len(sys.argv)<2: sys.exit(__doc__)
P=sorted(p for p in glob.glob(os.path.join(sys.argv[1],'track.*.ecsv')) if '.summary.' not in p); one=[]; exact=flag=seen=0
for p in P:
    r=rows(p)
    if not r or 'distance' not in r[0]: continue
    d=[float(x['distance']) for x in r if x['distance'] not in ('','nan')]
    if not d or max(abs(x-1) for x in d)>1e-6: continue
    one.append(os.path.basename(p)[9:-5]); exact+=median(d)==1; q=p.replace('.ecsv','.summary.ecsv')
    if os.path.exists(q): seen+=1; flag+=rows(q)[0]['InfoFlags'][1]!='0'
print(len(P),'paths read,',len(one),'with 1 kiloparsec everywhere:',', '.join(one)); print('exactly 1.0 in the middle:',exact,'| a little beside it:',len(one)-exact); print('marked as if a distance were there:',flag,'of',seen)
