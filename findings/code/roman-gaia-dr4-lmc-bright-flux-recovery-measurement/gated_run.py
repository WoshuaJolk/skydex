import os
for k in ("OMP_NUM_THREADS","OPENBLAS_NUM_THREADS","MKL_NUM_THREADS","NUMEXPR_NUM_THREADS"): os.environ.setdefault(k,"1")
import subprocess, sys, time
def load1(): return float(open("/proc/loadavg").read().split()[0])
def main():
    args=sys.argv[1:]
    while True:
        L=load1(); print(f"[gate] load1={L:.2f} (start only <40, never >=48)",flush=True)
        if L<40.0: break
        if L>=48.0: print("[gate] load>=48, waiting",flush=True)
        time.sleep(20)
    env=dict(os.environ)
    for k in ("OMP_NUM_THREADS","OPENBLAS_NUM_THREADS","MKL_NUM_THREADS","NUMEXPR_NUM_THREADS"): env[k]="1"
    cmd=["nice","-n","19","ionice","-c3"]+args
    print("launching:"," ".join(cmd),flush=True)
    r=subprocess.run(cmd,env=env); sys.exit(r.returncode)
if __name__=="__main__": main()
