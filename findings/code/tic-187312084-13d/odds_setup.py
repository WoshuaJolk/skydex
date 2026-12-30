"""Star table and simulated background stars (TRILEGAL) for the planet odds of TIC 187312084. Uses the installed copy of TRICERATOPS in a local folder (read only)."""
import sys, os, pickle, time, threading, numpy as np; sys.dont_write_bytecode = True; sys.path.append('triceratops_loader'); from trload import tr
d = './fpp'; os.makedirs(d, exist_ok=True); os.chdir(d); from triceratops.funcs import query_TRILEGAL, save_trilegal; RA, DEC = 207.2374, -10.477922; out = {}
def star():
    t = time.time()
    try: out['s'] = tr.target(ID=187312084, sectors=np.array([]), search_radius=8, mission='Kepler', ra=RA, dec=DEC); print('star table ok', round(time.time() - t), 's', out['s'].trilegal_fname, flush=True)
    except Exception as e: print('star table FAILED', repr(e)[:300], flush=True)
def tri():
    t = time.time()
    try: u = query_TRILEGAL(RA, DEC, verbose=0); print('TRILEGAL', save_trilegal(u, 187312084), round(time.time() - t), 's', flush=True)
    except Exception as e: print('TRILEGAL FAILED', repr(e)[:300], flush=True)
T = [threading.Thread(target=f, daemon=True) for f in (star, tri)]; [t.start() for t in T]; [t.join(600) for t in T]
if 's' in out: pickle.dump(out['s'], open('target.pkl', 'wb')); print(out['s'].stars.to_string())
print(os.listdir('.'))
