"""Recompute HD 18195 results from the embedded public initial conditions."""

import argparse
import csv
from pathlib import Path
from time import monotonic

HERE = Path(__file__).resolve().parent
MASSES = [
    0,
    1,
    *range(5, 80, 5),
    79,
    79.9,
    79.94,
    79.95,
    80,
    80.1,
    81,
    *range(85, 116, 5),
]


def save(file, items):
    t = monotonic()
    writer = None
    rows = []
    with file.open("w", newline="") as f:
        for row in items:
            if writer is None:
                writer = csv.DictWriter(f, fieldnames=row, lineterminator="\n")
                writer.writeheader()
            writer.writerow(row)
            f.flush()
            rows.append(row)
            print(file.name, len(rows), row["m"], round(monotonic() - t, 2), flush=True)
    return rows


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--stop-file", type=Path)
    parser.add_argument(
        "--stage", default="all", choices=("all", "family", "trials", "plot", "check")
    )
    args = parser.parse_args()

    def stop():
        return args.stop_file is not None and args.stop_file.exists()

    if stop():
        return
    if args.stage in ("all", "family"):
        from family import branch

        save(HERE / "family.csv", branch(MASSES, 1e-13, 1e-11, stop))
        # Smaller and nonuniform mass steps, different solver tolerances.
        masses = sorted(
            set(
                MASSES
                + [2.5, 77, 78, 79.5, 79.8, 79.92, 79.96, 79.98, 80.5]
                + [i + 2.5 for i in range(5, 115, 5)]
            )
        )
        save(HERE / "alternate.csv", branch(masses, 4e-13, 1e-10, stop))
        from orbit import ROUNDED

        rounded = [
            0,
            1,
            *range(5, 71, 5),
            72,
            72.6,
            72.64,
            72.65,
            72.7,
            73,
            75,
            80,
            85,
            90,
            95,
            100,
        ]
        save(HERE / "rounded.csv", branch(rounded, 1.0e-13, 1.0e-11, stop, ROUNDED))
    if args.stage in ("all", "check"):
        import contextlib
        import audit

        with (HERE / "reduced.csv").open("w", newline="") as out:
            with contextlib.redirect_stdout(out):
                audit.rows(HERE / "family.csv")
        import check_other

        check_other.rows(HERE / "reduced_other.csv", check_other.MASSES, stop)
    if args.stage in ("all", "trials"):
        from trials import trials

        with (HERE / "family.csv").open() as f:
            family = {float(r["m"]): r for r in csv.DictReader(f)}
        save(HERE / "trials.csv", trials(family, stop))
    if args.stage in ("all", "plot"):
        from figure import plot

        plot(HERE)


if __name__ == "__main__":
    main()
