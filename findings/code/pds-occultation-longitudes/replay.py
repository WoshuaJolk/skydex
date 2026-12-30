"""Restore the three Horizons samples for each station without an internet connection."""

from pathlib import Path
import json


def unpack():
    root = Path("histobs")
    root.mkdir(exist_ok=True)
    for key, s in json.load(open("observer.json")).items():
        p = root / key
        if not p.exists():
            p.write_text(json.dumps(dict(result=s)))


if __name__ == "__main__":
    unpack()
