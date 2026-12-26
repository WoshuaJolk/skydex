"""Run the population screen, the independent solver, the controls and the plot."""
from pathlib import Path
import sys
import subprocess

if __name__ == "__main__":
    for script in ("transits.py", "validate.py", "check.py", "controls.py", "figure.py"):
        subprocess.run([sys.executable, str(Path(__file__).resolve().with_name(script))],
                       check=True)
