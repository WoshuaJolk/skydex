import os
os.environ.setdefault("OMP_NUM_THREADS","1"); os.environ.setdefault("OPENBLAS_NUM_THREADS","1"); os.environ.setdefault("MKL_NUM_THREADS","1"); os.environ.setdefault("NUMEXPR_NUM_THREADS","1")
import subprocess, sys, time
def load1():
    return float(open("/proc/loadavg").read().split()[0])
def main():
    while True:
        L=load1(); print("[gate] load1=%.2f (start only <40, never >=48)"%L, flush=True)
        if L<40.0: break
        time.sleep(20)
    env=dict(os.environ)
    for k in ("OMP_NUM_THREADS","OPENBLAS_NUM_THREADS","MKL_NUM_THREADS","NUMEXPR_NUM_THREADS"): env[k]="1"
    cmd=["nice","-n","19","ionice","-c3"]+sys.argv[1:]
    print("launching: "+" ".join(cmd), flush=True)
    sys.exit(subprocess.run(cmd,env=env).returncode)
if __name__=="__main__": main()
