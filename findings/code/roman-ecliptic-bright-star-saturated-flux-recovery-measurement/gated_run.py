import os
for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS", "NUMEXPR_NUM_THREADS"):
    os.environ.setdefault(_v, "1")
# Gated launcher (muse_eclipticbrightflux brief): wait while 1-min load >= 40,
# never start at >= 48. One worker at a time. Single-threaded numeric env.
# On Linux this wraps with nice -n 19 ionice -c3; on macOS ionice is absent
# and only nice is used (see RULES.md).
import platform, shutil, subprocess, sys, time

def load1():
    if os.path.exists("/proc/loadavg"):
        return float(open("/proc/loadavg").read().split()[0])
    out = subprocess.check_output(["sysctl", "-n", "vm.loadavg"], text=True)
    return float(out.split()[1])

def main():
    args = sys.argv[1:]
    while True:
        L = load1()
        print(f"[gate] load1={L:.2f}", flush=True)
        with open("work/muse_eclipticbrightflux/load_log.txt", "a") as f:
            f.write(f"load1={L:.2f} before {' '.join(args)}\n")
        if L < 40.0:
            break
        time.sleep(30)
    env = dict(os.environ)
    for k in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS", "NUMEXPR_NUM_THREADS"):
        env[k] = "1"
    cmd = ["nice", "-n", "19"]
    if platform.system() == "Linux" and shutil.which("ionice"):
        cmd += ["ionice", "-c3"]
    cmd += args
    print("launching:", " ".join(cmd), flush=True)
    r = subprocess.run(cmd, env=env)
    sys.exit(r.returncode)

if __name__ == "__main__":
    main()
