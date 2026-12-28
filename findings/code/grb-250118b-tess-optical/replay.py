'''Verify the local data and reproduce the measurements. No downloads by default.'''
import argparse
from photometry import *
import astrometry,field,curve,ground
def main():
    p=argparse.ArgumentParser(description=__doc__)
    for option,help_text in [('sector','download sector 88, recompute controls and simulation'),('calibration','download TESS header, PRF and IPN map'),('screen','download 25 FFI strips and screen the full field'),('repeat','download comparison sectors'),('ztf','download the four matched ZTF science images'),('render','recreate WebP figures in the asset directory')]:
        p.add_argument('--'+option,action='store_true',help=help_text)
    args=p.parse_args()
    for line in (base/'sha256.txt').read_text().splitlines():
        digest,name=line.split('  ')
        check(hashlib.sha256((base/name).read_bytes()).hexdigest()==digest,name+' changed')
    print('Attached data hashes verified')
    cube=None
    if args.sector or args.calibration:
        import archive
        if args.calibration:archive.calibration()
        if args.sector:cube=archive.sector88()
    astrometry.run()
    curve.run(cube)
    field.run()
    if cube is not None:field.local(cube[0],cube[2],cube[1])
    ground.check_limits()
    ground.matched(args.ztf)
    if args.screen:
        import screen
        screen.download()
    if args.repeat:
        import recurrence
        recurrence.verify()
    if args.render:
        import render
        render.run();render.blink()
    print('Completed requested checks.')
if __name__=='__main__':main()
