import os
for _k in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS", "NUMEXPR_NUM_THREADS"):
    os.environ.setdefault(_k, "1")
# Gated launcher (muse_1043cosmic brief): wait while 1-min load >= 40,
# never start at >= 48 (waiting until <40 meets that by construction).
# One worker at a time. nice -n 19 (ionice -c3 where available).
import shutil
import subprocess
import sys
import time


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
            assert L < 48.0
            break
        time.sleep(15)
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
