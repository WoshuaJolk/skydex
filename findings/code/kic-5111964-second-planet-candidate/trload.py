"""Loads TRICERATOPS with stand-ins for optional packages that this calculation never uses. Prints what was replaced."""
import sys,types; from unittest.mock import MagicMock
sys.path.insert(0,"./pylib"); sys.modules["lightkurve"]=types.ModuleType("lightkurve"); OPT={"pyopencl","celerite","george","pyde","ldtk","semantic_version","tables","swift","batman","pyswarms"}; used=[]
for _ in range(12):
    try: import triceratops.triceratops as tr; break
    except ModuleNotFoundError as e:
        m=(e.name or "").split(".")[0]
        if m not in OPT: raise
        for k in (e.name,): sys.modules[k]=MagicMock(name=k)
        used.append(e.name)
        for k in [k for k in sys.modules if k.startswith(("pytransit","triceratops"))]: del sys.modules[k]
print("calculator loads; stand-ins:",used)
from pytransit import QuadraticModel as _Q
if not hasattr(_Q,"evaluate_pv"):   # renamed in newer PyTransit: columns are k, t0, p, a, i, e, w
    _Q.evaluate_pv=lambda s,pvp,ldc,copy=True: s.evaluate(pvp[:,0].copy(),ldc,pvp[:,1].copy(),pvp[:,2].copy(),pvp[:,3].copy(),pvp[:,4].copy(),pvp[:,5].copy(),pvp[:,6].copy())
