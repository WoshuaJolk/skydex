from ztf_fetch import *
import time
Path("ztf").mkdir(exist_ok=True)
q=pd.read_csv('nights.csv')
for r in q.itertuples():
 if not Path('ztf',f'ek_{r.filefracday}_diff.fits').exists():
    fetch(r,'diff','ek')
    if not Path('ztf',f'ek_{r.filefracday}_diff.fits').exists():time.sleep(4)
    time.sleep(.18)
