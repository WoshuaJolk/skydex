import os
for v in ('OMP_NUM_THREADS','OPENBLAS_NUM_THREADS','MKL_NUM_THREADS','NUMEXPR_NUM_THREADS'):
    os.environ[v] = '1'
import time

def load1():
    try:
        return float(open("/proc/loadavg").read().split()[0])
    except Exception:
        import subprocess
        return float(subprocess.check_output(["sysctl", "-n", "vm.loadavg"]).decode().split()[1])

def gate_wait(tag=""):
    """Wait while 1-min load >= 40 (task gate); never proceeds at >=48
    because the wait condition is load < 40. Returns (waits, load)."""
    waits = 0
    while True:
        L = load1()
        if L < 40:
            return waits, L
        waits += 1
        print(f"GATE-WAIT {tag} load={L:.1f} waits={waits}", flush=True)
        time.sleep(20)
