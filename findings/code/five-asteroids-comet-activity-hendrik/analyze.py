#!/usr/bin/env python3
# Runs the analysis script of every part and prints all numbers.
import os, subprocess, sys
H = os.path.dirname(os.path.abspath(__file__))
for part in ['comets-four', 'comet-2013bu1']:
    print("=====", part, flush=True)
    subprocess.run([sys.executable, os.path.join(H, part, "analyze.py")], check=True)
