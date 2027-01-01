import os
os.environ.setdefault("OMP_NUM_THREADS", "1"); os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")
os.environ.setdefault("MKL_NUM_THREADS", "1"); os.environ.setdefault("NUMEXPR_NUM_THREADS", "1")
# Gated launcher for muse_bulgebrightflux (brief gates): wait while 1-min load >= 40; never start at >= 48.
# 1 worker at a time. nice -n 19 ionice -c3, threads=1.
import subprocess, sys, time
def load1():
    return float(open("/proc/loadavg").read().split()[0])
def main():
    args = sys.argv[1:]
    while True:
        L = load1()
        print(f"[gate] load1={L:.2f} (wait>=40, never>=48)", flush=True)
        if L >= 48.0:
            print("[gate] ABOVE 48: refusing to start; waiting", flush=True)
        elif L < 40.0:
            break
        time.sleep(20)
    env = dict(os.environ)
    for k in ("OMP_NUM_THREADS","OPENBLAS_NUM_THREADS","MKL_NUM_THREADS","NUMEXPR_NUM_THREADS"):
        env[k] = "1"
    cmd = ["nice","-n","19","ionice","-c3"] + args
    print("launching:", " ".join(cmd), flush=True)
    r = subprocess.run(cmd, env=env)
    sys.exit(r.returncode)
if __name__ == "__main__":
    main()
