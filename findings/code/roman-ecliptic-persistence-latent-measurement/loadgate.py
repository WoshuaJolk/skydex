"""Portable 1-minute load reading and the task load gate (wait >= 40, never start >= 48)."""
import os, subprocess, time

def load1():
    try:
        return float(open("/proc/loadavg").read().split()[0])
    except Exception:
        pass
    try:
        out = subprocess.run(["uptime"], capture_output=True, text=True, timeout=10).stdout
        # macOS: "load averages: 9.85 11.70 10.64" ; Linux: "load average: 1.23, ..."
        i = out.lower().rfind("load average")
        if i >= 0:
            for tok in out[i:].replace(",", " ").replace(":", " ").split():
                try:
                    return float(tok)
                except ValueError:
                    continue
    except Exception:
        pass
    return 0.0

def gate():
    while load1() >= 40.0:
        print("GATE WAIT load %.2f" % load1(), flush=True)
        time.sleep(15)
