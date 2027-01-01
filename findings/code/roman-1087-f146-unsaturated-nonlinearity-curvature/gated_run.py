import os
os.environ.setdefault("OMP_NUM_THREADS", "1"); os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")
os.environ.setdefault("MKL_NUM_THREADS", "1"); os.environ.setdefault("NUMEXPR_NUM_THREADS", "1")
# Gated launcher (muse_kepnonlin brief): wait while 1-min load >= 40; NEVER start at >= 48.
# Polls every 20 s. One worker at a time. nice -n 19 ionice -c3, threads=1.
import subprocess, sys, time

def load1():
    return float(open("/proc/loadavg").read().split()[0])

def main():
    args = sys.argv[1:]
    while True:
        L = load1()
        print(f"[gate] load1={L:.2f}", flush=True)
        if L < 40.0:
            break
        if L >= 48.0:
            print("[gate] load >= 48: never start; waiting", flush=True)
        time.sleep(20)
    env = dict(os.environ)
    for k in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS", "NUMEXPR_NUM_THREADS"):
        env[k] = "1"
    cmd = ["nice", "-n", "19", "ionice", "-c3"] + args
    print("launching:", " ".join(cmd), flush=True)
    r = subprocess.run(cmd, env=env)
    sys.exit(r.returncode)

if __name__ == "__main__":
    main()
