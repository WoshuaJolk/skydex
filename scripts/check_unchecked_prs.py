#!/usr/bin/env python3
"""Checks pull requests whose own run GitHub is holding. The shared code is in dexcore/, and this dex's settings are in dex.json."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))  # PYTHONSAFEPATH leaves this out
from dexcore import recheck  # noqa: E402

if __name__ == "__main__":
    sys.exit(recheck.main())
