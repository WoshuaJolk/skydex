"""Rebuild the Skydex plot and check the four LOLA products. Python 3 + NumPy + requests.
Run in a scratch directory. Downloads about 165 MB on the first run.
"""
from pathlib import Path
import requests
import csv
import numpy as np

ROOT = 'https://pds-geosciences.wustl.edu/lro/lro-l-lola-3-rdr-v1/lrolol_1xxx/data/lola_rdr/lro_sm_10/'
PRODUCTS = [(9105,'111650212',189980), (9124,'111661400',190008),
            (9125,'111661554',190036), (9126,'111661747',72436)]

def audit(orbit, suffix, frames):
    path = Path('lolardr_' + suffix + '.dat')
    if not path.exists():
        with requests.get(ROOT + path.name, timeout=120) as r:
            r.raise_for_status()
            buf = r.content
        assert len(buf) == frames * 256
        path.write_bytes(buf)
    assert path.stat().st_size == frames * 256
    words = np.fromfile(path, '<i4').reshape(frames,64)
    spots = words[:,10:60].reshape(frames,5,10)
    flags = spots[:,:,9] & 255
    mm = spots[:,:,2].astype(np.int64) - 1737400000
    good = flags == 0
    assert np.all(spots[:,:,2][good] > 0)
    z = np.where(good, mm, np.nan)
    multiple = z[good.sum(1) >= 2]
    span = np.nanmax(multiple,1) - np.nanmin(multiple,1)
    print(orbit, 'multi-beam frames', len(span), 'over 1 km', (span>1000000).sum(),
          'max split (m)', span.max()/1000, 'bit 6 set', ((flags&64)!=0).sum())
    if orbit != 9124:
        return
    for pos in [np.nanargmin(z), np.nanargmax(z)]:
        i,j = np.unravel_index(pos,z.shape)
        print('record',i+1,'beam',j+1,'lon/lat',spots[i,j,:2]/1e7,'meters',z[i,j]/1000)
    # Seconds since first transmission, with unsigned fractional seconds.
    time = words[:,2] + words[:,3].astype('uint32') / 2**32
    minute = ((time-time[0])//60).astype(int)
    with open('profile.csv','w',newline='') as out:
        writer = csv.writer(out, lineterminator=chr(10))
        writer.writerow(['minute','low_km','median_km','high_km'])
        for k in np.unique(minute):
            v = z[minute==k]
            if np.isfinite(v).any():
                writer.writerow([k, *np.nanpercentile(v,[0,50,100])/1e6])

if __name__ == '__main__':
    for item in PRODUCTS:
        audit(*item)
    with requests.get('https://oderest.rsl.wustl.edu/livegds?query=glolardr&output=json',timeout=60) as r:
        r.raise_for_status()
        limits=r.json()['GDSResults']['Global_Parameters']
    print('Live limits (m), may change:', limits['GlobalMinTopo'],limits['GlobalMaxTopo'])
