#!/usr/bin/env python3
"""Who may change what in a pull request. The shared code is in dexcore/, and this dex's settings are in dex.json."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))  # PYTHONSAFEPATH leaves this out
from dexcore import policy  # noqa: E402

if __name__ == "__main__":
    sys.exit(policy.main())
