"""Produce a phase-folded evidence table and light-curve plot for TIC 4994176."""

import csv
from html import escape
import numpy as np
from astropy.timeseries import BoxLeastSquares

from fetch import DATA, ROOT, read
from search import REFERENCE, ztf_curve

SOURCE = "795543945991624448"


def main():
    row = next(row for row in read(DATA / "screened.csv") if row["source_id"] == SOURCE)
    period, epoch, width = (float(row[name]) for name in ("period", "epoch", "width"))
    dataset = []
    for band in ("zr", "zg"):
        _, _, time, mag, _ = ztf_curve(row, band)
        dataset.append((f"ZTF {band[-1]}", time + REFERENCE, mag))
    for sector in ("0021", "0048"):
        rows = read(DATA / f"{SOURCE}-TESS-{sector}.csv")
        time = np.array([float(record["bjd_tdb"]) for record in rows])
        mag = np.array([float(record["differential_tess_mag"]) for record in rows])
        dataset.append((f"TESS sector {int(sector)}", time, mag))

    # A period fit using TESS alone checks the ZTF prediction over the two-year gap.
    t = np.concatenate([part[1] for part in dataset[2:]]) - REFERENCE
    y = np.concatenate([part[2] - np.median(part[2]) for part in dataset[2:]])
    stats = BoxLeastSquares(t, -y).power(np.linspace(period - 0.00035, period + 0.00035, 501),
                                         [0.045, 0.055, 0.065, 0.075], oversample=16)
    best = int(np.argmax(stats.power))
    print("TESS-only local period", float(stats.period[best]), "box width",
          float(stats.duration[best]), "epoch", float(stats.transit_time[best]) + REFERENCE)

    edges = np.linspace(-0.5, 0.5, 51)
    medians = []
    path = ROOT / "tic-4994176-phase-photometry.csv"
    with path.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.writer(handle)
        writer.writerow(("survey_band_or_sector", "bjd_tdb", "phase", "relative_mag"))
        for label, time, mag in dataset:
            phase = (time - epoch + period/2) % period / period - 0.5
            out = (abs(phase) > 0.12) & (abs(phase) < 0.41)
            normalized = mag - np.median(mag[out])
            writer.writerows((label, f"{t:.8f}", f"{p:.6f}", f"{m:.6f}")
                             for t, p, m in zip(time, phase, normalized))
            eclipse = abs(phase) < width/(2*period)
            measured = float(np.median(normalized[eclipse]))
            flux_drop = 1 - 10**(-0.4*measured)
            secondary = abs(phase) > 0.48
            shoulder = (abs(phase) > 0.415) & (abs(phase) < 0.465)
            secondary_depth = np.median(normalized[secondary]) - np.median(normalized[shoulder])
            print(label, "cadences", len(time), "eclipse", int(eclipse.sum()),
                  "primary depth", round(measured, 5), "fractional flux", round(flux_drop, 4),
                  "secondary local contrast", round(float(secondary_depth), 4))
            points = []
            for lo, hi in zip(edges[:-1], edges[1:]):
                values = normalized[(phase >= lo) & (phase < hi)]
                if len(values) >= 3:
                    points.append(((lo + hi)/2, float(np.median(values))))
            medians.append((label, points))
    plot(medians, period)


def plot(series, period):
    x0, y0, width, height = 92, 45, 660, 330
    ymin, ymax = -0.07, 0.33
    color = ("var(--chart-1, #334e97)", "var(--chart-2, #047969)",
             "var(--chart-3, #c14a1b)", "var(--chart-4, #883f8d)")

    def x(value):
        return x0 + width * (value + 0.5)

    def y(value):
        return y0 + height * (value - ymin) / (ymax - ymin)

    parts = ['<svg viewBox="0 0 800 510" role="img" aria-label="Phase-folded light curves of TIC 4994176">']
    for value in (-0.05, 0, 0.05, 0.10, 0.15, 0.20, 0.25, 0.30):
        pos = y(value)
        parts.append(f'<path d="M {x0} {pos:.1f} h {width}" stroke="var(--border, #e1e8f0)"/>')
        parts.append(f'<text x="{x0-12}" y="{pos+4:.1f}" text-anchor="end">{value:+.2f}</text>')
    for value in (-0.5, -0.25, 0, 0.25, 0.5):
        pos = x(value)
        parts.append(f'<path d="M {pos:.1f} {y0} v {height}" stroke="var(--border, #e1e8f0)"/>')
        parts.append(f'<text x="{pos:.1f}" y="{y0+height+24}" text-anchor="middle">{value:g}</text>')
    parts.append(f'<text x="{x0+width/2}" y="430" text-anchor="middle">Orbital phase</text>')
    parts.append('<text x="26" y="210" text-anchor="middle" transform="rotate(-90 26 210)">Relative magnitude</text>')
    for index, (label, values) in enumerate(series):
        points = " ".join(f"{x(px):.1f},{y(py):.1f}" for px, py in values)
        parts.append(f'<polyline points="{points}" stroke="{color[index]}" fill="none" stroke-width="2.3"/>')
        for px, py in values:
            parts.append(f'<circle cx="{x(px):.1f}" cy="{y(py):.1f}" r="3" fill="{color[index]}"><title>'
                         f'{escape(label)} · phase {px:+.2f} · {py:+.3f} mag</title></circle>')
        parts.append(f'<circle cx="{92+index*170}" cy="467" r="4" fill="{color[index]}"/>')
        parts.append(f'<text x="{103+index*170}" y="472">{escape(label)}</text>')
    parts.append("</svg>")
    (ROOT / "tic-4994176-light-curve.html").write_text(
        '<!doctype html><meta charset="utf-8"><meta name="viewport" content="width=device-width">'
        '<title>TIC 4994176 eclipse evidence</title>'
        '<style>body{font:15px var(--font-sans,system-ui),sans-serif;color:var(--foreground,#17243a);margin:0}'
        'main{max-width:900px;margin:auto}p{line-height:1.45;margin:0}'
        'svg{display:block;width:100%;height:390px;font-size:17px;fill:var(--foreground,#17243a)}</style>'
        f'<main><p>TIC 4994176, folded on the ZTF period of {period:.6f} days. '
        'Points show median brightness in each phase bin. The main eclipse is at phase zero.</p>'
        + "".join(parts) + '</main>', encoding="utf-8"
    )


if __name__ == "__main__":
    main()
