#!/usr/bin/env python3
"""Merges pull requests that pass every check. The shared code is in dexcore/, and this dex's settings are in dex.json."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))  # PYTHONSAFEPATH leaves this out
from dexcore import merge  # noqa: E402

if __name__ == "__main__":
    sys.exit(merge.main())
