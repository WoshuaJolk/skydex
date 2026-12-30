"""Star table and simulated background stars for the planet odds. fppsetup.py KIC"""
import sys,os,pickle,time,glob,numpy as np,pandas as pd,threading
sys.path.append("ngc6819/scripts"); from trload import tr
kic=int(sys.argv[1]); x=pd.read_csv("ngc6791/data/iris_field.csv").drop_duplicates("kic").set_index("kic").loc[kic]; d=f"ngc6791/fpp_{kic}"; os.makedirs(d,exist_ok=True); os.chdir(d); from triceratops.funcs import query_TRILEGAL,save_trilegal; out={}
def star():
    try: out["s"]=tr.target(ID=kic,sectors=np.array([]),search_radius=4,mission="Kepler",ra=float(x.gra),dec=float(x.gdec)); print("star table ok",flush=True)
    except Exception as e: print("star table FAILED",repr(e)[:200],flush=True)
def tri():
    try: u=query_TRILEGAL(float(x.gra),float(x.gdec),verbose=0); print("TRILEGAL",save_trilegal(u,kic),flush=True)
    except Exception as e: print("TRILEGAL FAILED",repr(e)[:200],flush=True)
T=[threading.Thread(target=f,daemon=True) for f in (star,tri)]; [t.start() for t in T]; [t.join(80) for t in T]
if "s" in out: print(out["s"].stars[["ID","GAIAmag","mass","rad","Teff","plx","sep (arcsec)"]].head(6).to_string()); pickle.dump(out["s"],open("target.pkl","wb"))
print(os.listdir("."))
