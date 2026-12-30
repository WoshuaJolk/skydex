"""Standard-library check of the two matches from the four compact tables."""
import csv
from math import cos, radians, hypot, dist, log10
from pathlib import Path
P=Path(__file__).resolve().parent
def table(name):
    with (P/name).open(newline='') as f:return list(csv.DictReader(f))
def xy(row):
    return ((float(row['ra'])-197.546688)*cos(radians(-11.382672))*3600,
            (float(row['dec'])+11.382672)*3600)
hosts=sorted(table('optical.csv'),key=lambda s:float(s['ra']))
paper=sorted(table('huang.csv'),key=lambda s:float(s['ra']))
maps=table('channels.csv')
lines=table('lines.csv')
assert len(hosts)==len(paper)==2
assert len(lines)==74 and len({(s['x'],s['y']) for s in maps})==len(maps)==45*43
assert all(s['name']=='WALLABY_J131011-112257' and s['deblend']=='1' for s in paper)
assert [s['objid'] for s in hosts]==['4775','5253']
assert all(s['release']=='10000' and s['brickid']=='265306' for s in hosts)
assert all(0<int(s['objid']) and hypot(*xy(s))>15 for s in hosts)
window=[s for s in lines if abs(float(s['velocity'])-7258.4)<=144.2/2]
assert len(window)==35
print('Optical separation %.2f arcsec'%dist(*map(xy,hosts)))
for j,(name,half) in enumerate([('NW','high'),('SE','low')]):
    opt=xy(hosts[j])
    pos_match=dist(opt,xy(paper[j]))
    gas=max(maps,key=lambda t:float(t[half+'_mJy_beam']))
    peak=float(gas['east']),float(gas['north'])
    off=dist(opt,peak)
    key=name.lower()+'_mJy_beam'
    v=sum(float(t[key])*float(t['velocity']) for t in window)/sum(float(t[key]) for t in window)
    paper_v=299792.458*float(paper[j]['z_HI'])
    assert pos_match<0.51 and off<4.5 and abs(paper_v-v)<4.1
    assert dist(xy(hosts[1-j]),peak)>60 and abs(299792.458*float(paper[1-j]['z_HI'])-v)>60
    print('%s  center %.2f arcsec, Huang match %.3f arcsec, peak %.2f arcsec, measured vs Huang %.2f vs %.2f km/s'%(name,hypot(*opt),pos_match,off,v,paper_v))
r=22.5-2.5*log10(sum(float(s['flux_r']) for s in hosts))
scale=10**(.4*(20.457-r))
print('r=%.4f  light ratio %.3f  fixed-mass example %.3f'%(r,scale,63.44/scale))
assert round(scale,1)==20.4 and round(63.44/scale,2)==3.11
