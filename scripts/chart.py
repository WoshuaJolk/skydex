#!/usr/bin/env python3
"""Turn a CSV into the interactive chart on a finding's page.

    python3 scripts/chart.py findings/<id>.md data.csv --x "year=Year" --y "depth=Depth (m)"

It writes `viewer: data-plot` and `viewer_data.plot` into the entry, copies the CSV next to it, and records
which columns were used, so the checker can rebuild the chart and compare. Run it again to replace the chart.
It works the same way on a follow-up (`findings/followups/<parent-id>/<slug>.md`).
Write each column as `column` or `column=Label for readers`.

    --y a --y b        two sets of points
    --line model       a column drawn as a line, such as a model or a fit
    --err sigma        error bars, for the first --y
    --by group         one color for each value of a column
    --log x|y|xy       log scale
    --flip x|y|xy      reversed scale (magnitudes, years BCE)
    --fold 3.52        fold x on a period, and show phase
    --band 2 4         shade part of the x axis
"""
from __future__ import annotations

import argparse
import csv
import json
import math
import re
import shutil
import sys
from pathlib import Path

MAX_POINTS = 1500
MAX_LINE_ROWS = 20000
MAX_SERIES = 6


def split(spec: str) -> tuple[str, str]:
    col, _, label = spec.partition("=")
    return col.strip(), (label or col.replace("_", " ")).strip()


def number(text: str | None) -> float | None:
    try:
        value = float((text or "").strip())
    except ValueError:
        return None
    return value if math.isfinite(value) else None


def tidy(value: float, step: float) -> float | int:
    """Drop digits that are far too small to see on the chart."""
    out = round(value, max(0, -math.floor(math.log10(step)))) if step > 0 else value
    return int(out) if out == int(out) and abs(out) < 1e15 else out


def simplify(pts: list[list[float]], log: str) -> list[list[float]]:
    """Keep only the points that change the shape of a line."""
    at = [[math.log10(v) if axis in log else v for axis, v in zip("xy", p)] for p in pts]
    tall = (max(p[1] for p in at) - min(p[1] for p in at)) or 1
    keep, todo = {0, len(at) - 1}, [(0, len(at) - 1)]
    while todo:
        i, j = todo.pop()
        (x0, y0), (x1, y1) = at[i], at[j]
        gaps = [(abs(at[k][1] - (y0 + (y1 - y0) * (at[k][0] - x0) / ((x1 - x0) or 1))), k) for k in range(i + 1, j)]
        if gaps and max(gaps)[0] > tall / 2000:
            k = max(gaps)[1]
            keep.add(k)
            todo += [(i, k), (k, j)]
    return [pts[k] for k in sorted(keep)]


def build(rows: list[dict[str, str]], a: argparse.Namespace) -> tuple[dict, list[str]]:
    notes: list[str] = []
    x_col, x_label = split(a.x)
    points = [split(y) for y in a.y or []]
    lines = [split(y) for y in a.line or []]
    if not points and not lines:
        raise SystemExit("Give at least one --y or --line column.")
    need = [x_col, *(c for c, _ in points + lines), *([a.err] if a.err else []), *([a.by] if a.by else [])]
    missing = [c for c in need if c not in rows[0]]
    if missing:
        raise SystemExit(f"No column named {', '.join(missing)}. The file has: {', '.join(rows[0])}")
    if a.by and len(points) + len(lines) > 1:
        raise SystemExit("Use --by with one --y column.")

    wanted: list[tuple[str, str, str, str | None, str | None]] = []
    if a.by:
        style, (col, _) = ("points", points[0]) if points else ("line", lines[0])
        for group in dict.fromkeys(r[a.by].strip() for r in rows):
            if group:
                wanted.append((group, style, col, group, a.err))
    else:
        wanted += [(label, "points", col, None, a.err if i == 0 else None) for i, (col, label) in enumerate(points)]
        wanted += [(label, "line", col, None, None) for col, label in lines]
    if len(wanted) > MAX_SERIES:
        raise SystemExit(f"{len(wanted)} colors are too many to tell apart. Use {MAX_SERIES} or fewer.")

    series = []
    for label, style, col, group, err in wanted:
        pts, bad = [], 0
        for r in rows:
            if group is not None and r[a.by].strip() != group:
                continue
            if len(wanted) > 1 and not (r[col] or "").strip():
                continue
            x, y = number(r[x_col]), number(r[col])
            e = number(r[err]) if err else None
            if x is None or y is None or ("x" in a.log and x <= 0) or ("y" in a.log and y <= 0):
                bad += 1
                continue
            if a.fold:
                x = (x / a.fold) % 1.0
            pts.append([x, y] if e is None else [x, y, abs(e)])
        if bad:
            notes.append(f"{label}: left out {bad} rows with no usable number.")
        if not pts:
            raise SystemExit(f"{label}: no rows with numbers in both {x_col} and {col}.")
        if style == "line" or a.fold:
            pts.sort(key=lambda p: p[0])
        if style == "line" and not err:
            pts = simplify(pts[:: len(pts) // MAX_LINE_ROWS + 1], a.log) if len(pts) > MAX_LINE_ROWS else simplify(pts, a.log)
        if len(pts) > MAX_POINTS:
            total = len(pts)
            pts = [pts[round(i * (total - 1) / (MAX_POINTS - 1))] for i in range(MAX_POINTS)]
            notes.append(f"{label}: shows {MAX_POINTS} of {total} points, evenly spaced. Say so in the entry, and attach the full file.")
        series.append({"label": label, "style": style, "points": pts})

    def steps(axis: int, log: bool) -> float:
        vals = [p[axis] for s in series for p in s["points"]]
        return (min(vals) if log else (max(vals) - min(vals)) or abs(vals[0]) or 1) / 2000

    sx, sy = steps(0, "x" in a.log and not a.fold), steps(1, "y" in a.log)
    if (Path(__file__).parent / "location_guard.py").exists() and sx < 0.01 and sy < 0.01:
        # Two numbers with 3 decimals side by side look like a hidden place's coordinates to the checker.
        sx = 0.01
        notes.append("Rounded x to 2 decimals, so the checker does not take the points for coordinates. If that is too coarse, change the unit, such as m to mm.")
    for s in series:
        s["points"] = [[tidy(p[0], sx), *(tidy(v, sy) for v in p[1:])] for p in s["points"]]

    plot: dict = {
        "mode": "phase" if a.fold else "scatter",
        "x_label": f"Phase, period {a.fold:g}" if a.fold else x_label,
        "y_label": (points or lines)[0][1] if len(points) < 2 else (a.y_label or points[0][1]),
    }
    if a.y_label:
        plot["y_label"] = a.y_label
    for axis in "xy":
        if axis in a.log and not (a.fold and axis == "x"):
            plot[f"{axis}_log"] = True
        if axis in a.flip:
            plot[f"invert_{axis}"] = True
    if a.band:
        plot["highlight_x"] = a.band
    plot["series"] = series
    return plot, notes


def read_csv(path: Path) -> list[dict[str, str]]:
    with path.open(newline="", encoding="utf-8-sig") as f:
        rows = list(csv.DictReader(line for line in f if not line.startswith("#")))
    if not rows:
        raise SystemExit("The CSV has no rows under its header.")
    return rows


def recipe(a: argparse.Namespace, file: str) -> dict:
    """The file and columns behind a chart, enough to build it again."""
    out = {"file": file, "x": split(a.x)[0], "y": [split(c)[0] for c in a.y or []], "line": [split(c)[0] for c in a.line or []],
           "err": a.err, "by": a.by, "log": a.log, "fold": a.fold}
    return {k: v for k, v in out.items() if v}


def rebuild(made_from: dict, path: Path) -> list[list[list[float]]]:
    """Build the points again from the attached file. Used by check_finding.py."""
    a = argparse.Namespace(**{k: made_from.get(k) for k in ("x", "y", "line", "err", "by", "fold")}, log=made_from.get("log") or "", flip="", band=None, y_label=None)
    return [s["points"] for s in build(read_csv(path), a)[0]["series"]]


def list_file(head: str, file: str) -> tuple[str, bool]:
    """Add the CSV to reproduce.files, so readers can download it."""
    if file in re.sub(r"^viewer_data:.*?(?=^\S|\Z)", "", head, flags=re.M | re.S):
        return head, True
    item = f"- path: {file}\n{{0}}  label: The numbers in the chart\n"
    block = re.search(r"^reproduce:[^\n]*\n(?:(?:[ \t]+[^\n]*)?\n)*", head, re.M)
    if not block:
        return head + "reproduce:\n  files:\n    " + item.format("    "), True
    m = re.search(r"^( +)files:[ \t]*(\[\])?[ \t]*(?:#[^\n]*)?\n( *)(- )?", block[0], re.M)
    if not m:
        return head, False
    pad = m[3] if m[4] and not m[2] else m[1] + "  "
    if not m[2] and not m[4] and len(m[3]) > len(m[1]):
        return head, False
    new = f"{m[1]}files:\n{pad}{item.format(pad)}" + (m[3] + (m[4] or ""))
    return head[:block.start()] + block[0][:m.start()] + new + block[0][m.end():] + head[block.end():], True


def as_yaml(plot: dict) -> str:
    dump = lambda v: json.dumps(v, ensure_ascii=False)
    out = ["  plot:"]
    for key, value in plot.items():
        if key != "series":
            out.append(f"    {key}: {dump(value)}")
    out.append("    series:")
    for s in plot["series"]:
        out += [f"      - label: {dump(s['label'])}", f"        style: {s['style']}", "        points:"]
        pts = s["points"]
        for i in range(0, len(pts), 8):
            tail = "," if i + 8 < len(pts) else "]"
            out.append(("          [" if i == 0 else "           ") + ", ".join(dump(p) for p in pts[i:i + 8]) + tail)
    return "\n".join(out) + "\n"


def write_into(text: str, block: str, file: str | None = None, followup: bool = False) -> tuple[str, bool]:
    """Put the chart into the front matter and leave every other line as it was."""
    m = re.match(r"---\n(.*?\n)---\n", text, re.S)
    if not m:
        raise SystemExit("The entry needs front matter between two --- lines.")
    head = m[1]
    if followup:
        if re.search(r"^plot:", head, re.M):
            raise SystemExit("Remove the old `plot:` block from the follow-up first, then run this again.")
    elif re.search(r"^viewer:.*$", head, re.M):
        head = re.sub(r"^viewer:.*$", "viewer: data-plot", head, count=1, flags=re.M)
    else:
        head += "viewer: data-plot\n"
    vd = re.search(r"^viewer_data:[^\n]*\n(?:(?:[ \t]+[^\n]*)?\n)*", head, re.M)
    if vd:
        first = vd[0].split("\n", 1)[0].split("#")[0].strip()
        if first not in ("viewer_data:", "viewer_data: {}", "viewer_data: null"):
            raise SystemExit("Write viewer_data over several lines first, then run this again.")
        rest = vd[0].split("\n", 1)[1]
        rest = re.sub(r"^  plot:[^\n]*\n(?:(?:   +[^\n]*)?\n)*", "", rest, count=1, flags=re.M)
        head = head[:vd.start()] + "viewer_data:\n" + block + rest + head[vd.end():]
    else:
        head += "viewer_data:\n" + block
    head, listed = list_file(head, file) if file else (head, True)
    return "---\n" + head + "---\n" + text[m.end():], listed


def main(argv: list[str] | None = None) -> int:
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("entry", type=Path)
    p.add_argument("csv", type=Path)
    p.add_argument("--x", required=True)
    p.add_argument("--y", action="append")
    p.add_argument("--line", action="append")
    p.add_argument("--err")
    p.add_argument("--by")
    p.add_argument("--y-label")
    p.add_argument("--log", default="", choices=["", "x", "y", "xy"])
    p.add_argument("--flip", default="", choices=["", "x", "y", "xy"])
    p.add_argument("--fold", type=float)
    p.add_argument("--band", type=float, nargs=2)
    a = p.parse_args(argv)
    if a.fold is not None and a.fold <= 0:
        p.error("--fold needs a period above 0")
    plot, notes = build(read_csv(a.csv), a)
    text = a.entry.read_text(encoding="utf-8")
    file = None
    folder = a.entry.resolve().parent
    followup = folder.parent.name == "followups"
    parent = folder.parent.parent / f"{folder.name}.md"
    if followup and not parent.is_file():
        raise SystemExit(f"There is no finding called {folder.name}. Save the follow-up under findings/followups/<parent-id>/.")
    if any(re.search(r"^location:\s*[\"']?withheld", t, re.M) for t in (text, parent.read_text(encoding="utf-8") if followup else "")):
        notes.append("This find is withheld, so the CSV was not attached. Never publish a file that gives the place away.")
    else:
        file = (f"findings/followups/{folder.name}" if followup else "findings") + f"/code/{a.entry.stem}/{a.csv.name}"
        home = folder / "code" / a.entry.stem / a.csv.name
        if home != a.csv.resolve():
            if home.exists() and home.read_bytes() != a.csv.read_bytes():
                raise SystemExit(f"{file} already exists and is different. Rename your CSV, or replace that file first.")
            home.parent.mkdir(parents=True, exist_ok=True)
            shutil.copyfile(a.csv, home)
        plot = {"made_from": recipe(a, file), **plot}
    text, listed = write_into(text, as_yaml(plot), file, followup)
    a.entry.write_text(text, encoding="utf-8")
    if not listed:
        notes.append(f"Add {file} to `reproduce.files` yourself.")
    for s in plot["series"]:
        xs, ys = [q[0] for q in s["points"]], [q[1] for q in s["points"]]
        print(f"{s['label']}: {len(xs)} {s['style']}, x {min(xs)} to {max(xs)}, y {min(ys)} to {max(ys)}")
    for n in notes:
        print("Note:", n)
    print(f"Chart written to {a.entry}. Check that the ranges above look right, then run scripts/check_finding.py.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
