"""Recalculate ratios and the offset from derived data. Python 3, offline."""
from pathlib import Path
import csv, math, statistics
base=Path(__file__).parent
def read(name):
    with (base/name).open() as f:
        return list(csv.DictReader(f))
m=read('measurements.csv')
f=[float(row['flux_mJy']) for row in m]
print('1974 / 2003 near 5 GHz:',round(f[1]/f[5],1))
print('1999 / 2020 near 1.4 GHz:',round(statistics.mean(f[3:5])/f[7],1))
# East and north offsets from the PS1 stack reference, in arcseconds.
radio=((337.12955667-337.12940934)*3600*math.cos(math.radians(-25.13153)),
       (-25.13184883+25.13152569)*3600)
for method,r in [('rotation',3),('gaussian',3),('peak',0),('rotation',12)]:
    xy=[(float(row['east']),float(row['north'])) for row in read('fits.csv')
        if row['method']==method and float(row['radius'])==r]
    assert len(xy)==8
    centre=list(map(statistics.median,zip(*xy)))
    sep=[math.dist(p,radio) for p in xy]
    print(method,r,'median centre to radio (arcsec):',round(math.dist(centre,radio),3),
          'individual range:',round(min(sep),3),round(max(sep),3))
peaks=[float(r['flux_mJy']) for r in m if r['instrument']=='VLASS']
assert len(peaks)==4
print('NVSS / RACS-mid:',round(f[2]/f[7],2),'retained percent:',round(100*f[7]/f[2],1))
print('VLASS median peak at 3 GHz:',statistics.median(peaks))
# S proportional to frequency to the minus one, approximate and illustrative.
print('Parkes / VLASS at 2.7 GHz assuming alpha=-1:',round(f[0]/(statistics.median(peaks)*3/2.7)))
a,b=m[2],m[7]
rel=math.hypot(float(a['error_mJy'])/f[2],float(b['error_mJy'])/f[7])
print('Decline percent and error in percentage points:',round(100*(1-f[7]/f[2]),1),round(100*f[7]/f[2]*rel,1))
print('Factor and propagated error:',round(f[2]/f[7],2),round(f[2]/f[7]*rel,2))
controls=[float(r['ratio']) for r in read('controls.csv') if r['NVSS']!='222830-250755' and r['flag']=='0' and r['n45']=='1']
print('Controls, median and lowest ratio:',len(controls),statistics.median(controls),min(controls))
