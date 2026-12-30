# the jump of reference stars with our own speeds (same method as rvs.py)
import sys,json,numpy as np,subprocess
n=sys.argv[1]; src=open('rvs.py').read().split("if __name__")[0].replace("glob.glob('sp/ADP*.fits')","glob.glob('ref/%s/*.fits')"%n).replace("s['snr']<80","s['snr']<800").replace('Pool(8)','Pool(3)').replace('range(4)','range(3)'); exec(src)
import io,contextlib
b=io.StringIO()
with contextlib.redirect_stdout(b): o=go(lambda t:True,'all',0)
i=np.array([r['bjd']>2457000 for r in o]); f=lambda k:np.median([r[k] for r,z in zip(o,i) if z])-np.median([r[k] for r,z in zip(o,i) if not z])
print('%s: %d old, %d new spectra; jump in the header %.1f, ours %.1f (blue %.1f red %.1f); scatter ours old %.1f new %.1f'%(n,(~i).sum(),i.sum(),f('header'),f('rv'),f('blue'),f('red'),*[1.4826*np.median(abs(x-np.median(x))) for x in(np.array([r['rv'] for r in o])[~i],np.array([r['rv'] for r in o])[i])]))
