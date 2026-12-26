"""Recompute orbit fits, profile fits, checks and plot without network access."""

import argparse
from contextlib import redirect_stdout
from pathlib import Path
import shutil

from analyse import DEFAULT, HERE, run
from crosscheck import GRID, scan
from eclipses import rows
from figure import draw
from verify import check, profiles


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--parent", type=Path, default=DEFAULT)
    parser.add_argument(
        "--output", type=Path, default=Path("tic167692429-reproduction")
    )
    parser.add_argument(
        "--saved",
        action="store_true",
        help="Use the supplied orbital elements and grid for a quick check",
    )
    args = parser.parse_args()
    if args.output.resolve() == HERE:
        parser.error("Use a separate output folder")
    run(args.parent, args.output, cache=HERE / "solutions.csv" if args.saved else None)
    if args.saved:
        shutil.copyfile(HERE / "crosscheck.csv", args.output / "crosscheck.csv")
    else:
        with (args.output / "crosscheck.csv").open("w", newline="") as f:
            with redirect_stdout(f):
                scan(HERE / "qlp.csv", GRID, starts=(0.015, 0.11, 0.25, 0.45, 0.70))
    # This optional archive check requires 10 further FITS files to regenerate.
    shutil.copyfile(HERE / "grazing.csv", args.output / "grazing.csv")
    check(args.output)
    profiles(args.parent, rows(args.output, "solutions.csv")[0])
    draw(args.output, args.output / "figure.webp")


if __name__ == "__main__":
    main()
