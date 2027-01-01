import os
os.environ.setdefault("OMP_NUM_THREADS", "1"); os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")
os.environ.setdefault("MKL_NUM_THREADS", "1"); os.environ.setdefault("NUMEXPR_NUM_THREADS", "1")
# Gated launcher (muse_bulgepsfspatial brief): wait while 1-min load >= 40,
# never start at >= 48. One worker at a time. nice -n 19 (ionice -c3 where
# available, i.e. Linux); single-threaded numeric env.
import shutil, subprocess, sys, time

def load1():
    try:
        return float(open("/proc/loadavg").read().split()[0])
    except OSError:
        return float(os.getloadavg()[0])

def main():
    args = sys.argv[1:]
    while True:
        L = load1()
        print(f"[gate] load1={L:.2f}", flush=True)
        if L < 40.0:
            break
        if L >= 48.0:
            print("[gate] load >= 48: refusing to start", flush=True)
            sys.exit(75)
        time.sleep(30)
    env = dict(os.environ)
    for k in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS", "NUMEXPR_NUM_THREADS"):
        env[k] = "1"
    pre = ["nice", "-n", "19"]
    if shutil.which("ionice"):
        pre += ["ionice", "-c3"]
    cmd = pre + args
    print("launching:", " ".join(cmd), flush=True)
    r = subprocess.run(cmd, env=env)
    sys.exit(r.returncode)

if __name__ == "__main__":
    main()
