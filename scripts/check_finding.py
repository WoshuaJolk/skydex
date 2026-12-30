#!/usr/bin/env python3
"""
skydex finding checker — universal, domain-agnostic hygiene + cross-domain duplicate & known-object flagging.

Works for any astronomical finding (not limited to any fixed set of subfields or object classes).

Hard-fail checks (exit 1):
  1. Hygiene: rejects bulk binaries (>500 KB or FITS/NPZ/HDF5/etc.), leaked credentials/tokens, and local paths.
  2. Parse & basic structure: valid YAML frontmatter with minimal identity fields (`id`, `claim`, `kind`).
  3. Data file receipts: computes sha256 for companion files under `findings/`.

Advisory checks (reported as CLEAR / MATCH_FOUND / UNAVAILABLE / SKIPPED — never fail CI on remote outages):
  4. Internal `skydex` cross-domain dedup across ALL existing `findings/*.md`:
     - Exact or normalized identifier/alias overlap (accepts any list or key-value map of IDs)
     - Sky-cone overlap (60" stationary; 2.0 deg when either entry is `moving: true`)
  5. External all-domain known-object lookups (parallel, triggered only when point-source `coords` are supplied):
     - SIMBAD TAP (broad astrophysical aggregator: stars, pulsars, X-ray/radio, lenses, galaxies, clusters, exoplanets)
     - NED TAP (extragalactic: galaxies, quasars, AGN, lenses, clusters, SNe, FRB hosts)
     - Gaia DR3 TAP (all-sky 1.8B stars & bright blends, including Dec < -30°)
     - ALeRCE / ZTF Broker (optical transients, supernovae, TDEs, CVs, AGN)
     - AAVSO VSX via VizieR (variable stars & eclipsing binaries)
     - NASA Exoplanet Archive TAP (confirmed exoplanets & hosts)
     - IMCCE SkyBoT (moving Solar System bodies at `epoch_mjd`, only when `moving: true`)
"""
from __future__ import annotations

import argparse
import concurrent.futures
import csv
from dataclasses import dataclass
import datetime as dt
from functools import cache
import hashlib
import io
import json
import math
import os
import pathlib
import re
import ssl
import sys
import urllib.parse
import urllib.request
from typing import Any

try:
    import verify_ades_sig as _ades_sig  # type: ignore[import-not-found]
except ImportError:
    _ades_sig = None

try:
    import uat as _uat  # type: ignore[import-not-found]
except ImportError:
    _uat = None

try:
    import yaml
except ImportError:
    print("ERROR: PyYAML is required (`pip install pyyaml`).", file=sys.stderr)
    sys.exit(2)

try:
    import certifi
    SSL_CTX = ssl.create_default_context(cafile=certifi.where())
except ImportError:
    SSL_CTX = ssl.create_default_context()

try:
    import chart
except ImportError:
    try:
        from scripts import chart
    except ImportError:
        chart = None

REPO_ROOT = pathlib.Path(os.environ.get("SKYDEX_REPO_ROOT") or pathlib.Path(__file__).resolve().parent.parent).resolve()
FINDINGS_DIR = REPO_ROOT / "findings"

FORBIDDEN_EXTS = {
    ".fits", ".fit", ".fz", ".fts", ".npz", ".npy", ".h5", ".hdf5",
    ".tar", ".gz", ".zip", ".parquet", ".pkl", ".bin",
    ".so", ".dylib", ".dll", ".exe", ".o", ".a", ".pyc",
}
ALLOWED_IMAGE_EXTS = {".webp", ".jpg", ".jpeg", ".png", ".svg"}
MAX_FILE_BYTES = 500 * 1024  # 500 KB for text/markdown/small tables
MAX_IMAGE_BYTES = 150 * 1024  # 150 KB per compressed cutout/figure (512x512 WebP q=82 is ~30-70 KB)

SECRET_PATTERNS = [
    (re.compile(r"gh[pousr]_[A-Za-z0-9_]{20,}"), "GitHub token"),
    (re.compile(r"sk-[A-Za-z0-9]{20,}"), "API secret key"),
    (re.compile(r"AKIA[0-9A-Z]{16}"), "AWS access key"),
    (re.compile(r"-----BEGIN (RSA |EC |OPENSSH )?PRIVATE KEY-----"), "Private key"),
    (re.compile(r"Bearer\s+[A-Za-z0-9\-._~+/]{24,}={0,2}"), "Bearer token"),
]

LOCAL_PATH_PATTERNS = [
    re.compile(r"(?<!\w)/Users/[A-Za-z0-9._-]+/"),
    re.compile(r"(?<!\w)/home/[A-Za-z0-9._-]+/"),
    re.compile(r"(?<!\w)[A-Z]:\\Users\\[A-Za-z0-9._-]+\\"),
]

ISO_DATE_RE = re.compile(r"^\d{4}-\d{2}-\d{2}$")
VALID_FOLLOWUP_KINDS = {
    "follow-up",
    "correction",
    # Legacy kinds accepted for backwards compatibility (rendered as follow-up / correction)
    "recovery",
    "precovery",
    "refinement",
    "audit",
    "refutation",
    "note",
}
FOLLOWUP_MD_RE = re.compile(r"^findings/followups/([^/_][^/]*)/([^/_][^/]*)\.md$")
UA = {"User-Agent": "skydex-checker/1.0"}

# Unified real-data-only viewers for skydex.org/<id> (never synthetic filler)
VALID_VIEWERS = {"solar-orbit", "data-plot", "graph", "sky-cutout", "sky-map", "figure"}
VIEWER_REQUIRED_FIELDS: dict[str, list[str]] = {
    "solar-orbit": [],
    "data-plot": ["plot"],
    "graph": ["plot"],
    "sky-cutout": [],
    "sky-map": ["sky_map"],
    "figure": [],
}


def finite_number(value: Any) -> bool:
    if isinstance(value, bool) or not isinstance(value, (int, float, str)):
        return False
    try:
        return math.isfinite(float(value))
    except (ValueError, OverflowError):
        return False


def valid_orbit(row: Any) -> bool:
    if not isinstance(row, dict):
        return False
    src = row.get("el") if isinstance(row.get("el"), dict) else row
    groups = (
        ("a", "a_au"),
        ("e", "ecc"),
        ("i", "i_deg", "incl", "inc"),
        ("node", "node_deg", "Omega", "om", "lan", "omega_big", "long_node"),
        ("peri", "peri_deg", "omega", "w", "argperi", "arg_peri"),
    )
    return all(any(finite_number(src.get(k)) for k in keys) for keys in groups)


def check_solar_orbit(data: dict[str, Any]) -> list[str]:
    errors = []
    if not any(data.get(k) is not None for k in ("el", "orbits", "orbits_file", "dots")):
        return ["supply el + obs_jd, orbits, orbits_file or dots"]
    el = data.get("el")
    if el is not None:
        dates = data.get("obs_jd")
        dates = dates if isinstance(dates, list) else [dates]
        if not valid_orbit(el) or not all(finite_number(el.get(k)) for k in ("M0", "n", "epoch")):
            errors.append("el requires finite a, e, i, node, peri, M0, n and epoch")
        if not dates or not all(finite_number(jd) for jd in dates):
            errors.append("obs_jd must be a finite Julian date or a nonempty list of dates")

    for field in ("orbits", "orbits_file"):
        rows = data.get(field)
        if rows is None:
            continue
        if field == "orbits_file":
            try:
                if not isinstance(rows, str) or not rows.strip():
                    raise ValueError("expected a repository-relative CSV or JSON path")
                ref = pathlib.Path(rows.strip())
                root_resolved = REPO_ROOT.resolve()
                path = (root_resolved / ref).resolve()
                if ref.is_absolute() or not path.is_relative_to(root_resolved) or not path.is_file():
                    raise ValueError("expected a file inside the repository")
                if path.stat().st_size > MAX_FILE_BYTES:
                    raise ValueError("catalog exceeds 500 KB")
                with path.open(encoding="utf-8-sig", newline="") as src:
                    if path.suffix.lower() == ".csv":
                        rows = list(csv.DictReader(src, skipinitialspace=True))
                    elif path.suffix.lower() == ".json":
                        rows = json.load(src)
                        if isinstance(rows, dict):
                            rows = rows.get("objects") if isinstance(rows.get("objects"), list) else rows.get("orbits")
                    else:
                        raise ValueError("expected CSV or JSON")
            except (ValueError, OSError, csv.Error, RuntimeError) as exc:
                errors.append(f"invalid orbits_file ({exc})")
                continue
        if not isinstance(rows, list) or not rows or not all(valid_orbit(row) for row in rows):
            errors.append(f"{field} requires orbit rows with finite a, e, i, node and peri")

    dots = data.get("dots")
    if dots is not None:
        if not isinstance(dots, list) or not dots:
            errors.append("dots must be a nonempty list")
        else:
            for idx, point in enumerate(dots):
                if isinstance(point, dict) and all(finite_number(point.get(k)) for k in ("x", "y", "z")):
                    continue
                if (isinstance(point, list) and len(point) in (2, 3) and all(map(finite_number, point))
                        and 0 <= float(point[0]) <= 360 and -90 <= float(point[1]) <= 90):
                    continue
                errors.append(f"invalid dots[{idx}] (expected [ra, dec, optional distance] or x/y/z)")
                break
    return errors


def check_map(data: Any, x: str, y: str) -> list[str]:
    """The map draws nothing for a point or area with other field names, so say so here."""
    number = lambda v: isinstance(v, (int, float)) and not isinstance(v, bool)  # noqa: E731
    if not isinstance(data, dict):
        return ["must hold `points` or `footprints`"]
    errs = []
    for field, keys in (("points", (y, x)), ("footprints", (f"{y}_min", f"{y}_max", f"{x}_min", f"{x}_max"))):
        rows = data.get(field) or []
        if not isinstance(rows, list) or not all(isinstance(r, dict) and all(number(r.get(k)) for k in keys) for r in rows):
            errs.append(f"every item in `{field}` needs numbers for `{'`, `'.join(keys)}`, spelled that way")
    if not errs and not any(data.get(k) for k in ("points", "footprints", "polygons", "country")):
        errs.append("needs at least one of `points` or `footprints`")
    return errs


# Charts in entries checked before this date may still have their points typed in by hand.
CHARTS_NEED_A_FILE_FROM = "2027-01-01"


def check_chart_source(meta: dict[str, Any], plot: dict[str, Any], hidden: bool = False) -> tuple[list[str], str]:
    """Rebuild a chart from its attached CSV and compare every point."""
    made = plot.get("made_from")
    followup = bool(meta.get("parent"))
    checked = meta.get("date") if followup else (meta.get("known_check") or {}).get("date") if isinstance(meta.get("known_check"), dict) else None
    if made is None and not hidden and str(checked or "") >= CHARTS_NEED_A_FILE_FROM and ISO_DATE_RE.match(str(checked)):
        return ["the chart has no data file. Put its numbers in a CSV and run `scripts/chart.py`, which attaches the file for you"], ""
    if made is None:
        return [], "not linked to an attached file, so its numbers were not checked (use `scripts/chart.py`)"
    file = made.get("file") if isinstance(made, dict) else None
    home = f"findings/followups/{meta.get('parent')}/code/{meta.get('id')}/" if followup else f"findings/code/{meta.get('id')}/"
    if not isinstance(file, str) or not file.startswith(home) or ".." in file or not file.endswith(".csv"):
        return [f"`plot.made_from.file` must be a CSV in `{home}`"], ""
    files = (meta.get("reproduce") or {}).get("files") if isinstance(meta.get("reproduce"), dict) else None
    if file not in [f.get("path") if isinstance(f, dict) else f for f in files or []]:
        return [f"list `{file}` under `reproduce.files`, so readers can download the numbers in the chart"], ""
    path = REPO_ROOT / file
    if path.is_symlink() or not path.is_file():
        return [f"the chart's file `{file}` is missing"], ""
    if chart is None:
        return [], "numbers not checked (chart.py is not available)"
    if path.stat().st_size > 2_000_000:
        return [f"`{file}` is over 2 MB. Attach only the numbers in the chart"], ""
    try:
        want = chart.rebuild(made, path)
    except SystemExit as exc:
        return [f"the chart cannot be rebuilt from `{file}`: {exc}"], ""
    except Exception as exc:  # noqa: BLE001 - anything wrong in the file is the author's to fix
        return [f"the chart cannot be rebuilt from `{file}` ({type(exc).__name__})"], ""
    have = [s.get("points") for s in plot.get("series") or [] if isinstance(s, dict)]
    if have != want:
        return [f"the chart does not match `{file}`. Run `scripts/chart.py` again, and do not edit the points by hand"], ""
    return [], f"every point matches `{file}`"


def check_plot_series(series: list[Any], rel: str, prefix: str) -> list[str]:
    """Require a label and finite numeric rows for each plot series."""
    errs: list[str] = []
    for idx, s in enumerate(series):
        if not isinstance(s, dict):
            errs.append(f"`{rel}`: `{prefix}.series[{idx}]` must be a mapping with `label` and `points`")
            continue
        points = s.get("points")
        if not isinstance(points, list) or not points or any(
            not isinstance(row, list) or len(row) not in (2, 3) or not all(map(finite_number, row))
            for row in points
        ):
            errs.append(f"`{rel}`: `{prefix}.series[{idx}].points` requires finite [x, y] or [x, y, yerr] rows")
        lbl = s.get("label")
        if not isinstance(lbl, str) or not lbl.strip():
            hint = " (found `name` instead — rename `name` to `label`)" if "name" in s else ""
            errs.append(
                f"`{rel}`: `{prefix}.series[{idx}]` requires a non-empty string `label`{hint} "
                f"(missing `label` crashes compact/mobile plot rendering)"
            )
    return errs

# Prefix normalization so e.g. `identifiers: ["TIC 420814525"]` matches `identifiers: {tic: 420814525}`
KNOWN_ID_PREFIX_RE = re.compile(
    r"^(GAIA\s*DR[1234]\s*|TIC\s*|KIC\s*|EPIC\s*|TOI[\s-]*|KOI[\s-]*|"
    r"2MASS\s*|WISEA?\s*|SDSS\s*|PS1\s*|ZTF\s*|AT\s*|SN\s*|FRB\s*|PSR\s*|GW\s*|GRB\s*)"
)

# Findings where the target is a companion, orbit, dip, or phenomenon ON a known catalogued host star
HOST_STAR_KIND_TOKENS = (
    "black-hole", "black_hole", "bh", "companion", "exoplanet", "planet",
    "binary", "multiple", "triple", "dipper", "blackout", "variable",
    "flare", "debris", "disk", "transit", "eclipse", "eclipsing",
    "microlens", "white-dwarf-binary", "pulsar-binary",
)

# SIMBAD otypes that indicate a companion / binary / compact object / planet is ALREADY catalogued
SIMBAD_COMPANION_OTYPES = {
    "BH", "BH?", "SB*", "EB*", "EB*Algol", "EB*betLyr", "EB*WUMa",
    "**", "X", "XB*", "LMXB", "HMXB", "CV*", "Sy*", "Pl", "Pl?",
    "El*", "NS*", "PSR", "BD*", "BD?",
}


def is_host_star_finding(meta: dict[str, Any]) -> bool:
    if meta.get("known_host") is True:
        return True
    if meta.get("moving") is True:
        return False
    kind = str(meta.get("kind") or "").lower()
    if "rv" in re.split(r"[^a-z0-9]+", kind) or any(tok in kind for tok in HOST_STAR_KIND_TOKENS):
        return True
    return False


def extract_gaia_source_ids(meta: dict[str, Any]) -> list[int]:
    """Extract 16-19 digit Gaia source_id integers from identifiers or name."""
    found: list[int] = []
    seen: set[int] = set()
    blobs: list[str] = [str(meta.get("name") or "")]
    for tok in extract_identifiers(meta):
        blobs.append(tok)
    for b in blobs:
        for m in re.finditer(r"\b(\d{16,19})\b", b):
            val = int(m.group(1))
            if val not in seen:
                seen.add(val)
                found.append(val)
    return found


def extract_literature_queries(meta: dict[str, Any]) -> list[str]:
    """Pick up to 2 clean, specific catalog designations for OpenAlex / arXiv title+abstract search."""
    candidates: list[str] = []
    raw_ids = meta.get("identifiers")
    raw_list: list[str] = []
    if isinstance(raw_ids, list):
        raw_list = [str(x).strip() for x in raw_ids if str(x).strip()]
    elif isinstance(raw_ids, dict):
        for k, v in raw_ids.items():
            s = str(v).strip()
            if s:
                raw_list.append(s if " " in s else f"{k} {s}")
    elif isinstance(raw_ids, str) and raw_ids.strip():
        raw_list = [raw_ids.strip()]

    # Prefer well-known literature designations (HD, HIP, TIC, KIC, 2MASS, PSR, AT/SN, Gaia DR3/DR4)
    priority_re = re.compile(
        r"^(HD|HIP|HR|TYC|BD|CD|CPD|GJ|Gliese|TIC|KIC|EPIC|TOI|KOI|PSR|FRB|GW|GRB|AT|SN|ZTF|Gaia\s*DR[234])\s+[A-Za-z0-9.+-]{3,}$",
        re.IGNORECASE,
    )
    for item in raw_list:
        norm = re.sub(r"\s+", " ", item).strip()
        if priority_re.match(norm) and norm not in candidates:
            candidates.append(norm)
    return candidates[:2]


def parse_frontmatter(path: pathlib.Path) -> tuple[dict[str, Any] | None, str, str | None]:
    txt = path.read_text(encoding="utf-8", errors="replace")
    if not txt.startswith("---"):
        return None, txt, "missing YAML frontmatter opening `---`"
    parts = txt.split("---", 2)
    if len(parts) < 3:
        return None, txt, "unclosed YAML frontmatter"
    try:
        meta = yaml.safe_load(parts[1])
    except Exception as exc:
        return None, txt, f"invalid YAML frontmatter: {exc}"
    if not isinstance(meta, dict):
        return None, txt, "YAML frontmatter must be a mapping"
    return meta, parts[2], None


def ang_sep_arcsec(ra1: float, dec1: float, ra2: float, dec2: float) -> float:
    r1, d1, r2, d2 = map(math.radians, (ra1, dec1, ra2, dec2))
    sin_d = math.sin(0.5 * (d2 - d1))
    sin_r = math.sin(0.5 * (r2 - r1))
    a = min(1.0, sin_d * sin_d + math.cos(d1) * math.cos(d2) * sin_r * sin_r)
    return math.degrees(2.0 * math.asin(math.sqrt(a))) * 3600.0


def extract_coords(meta: dict[str, Any]) -> tuple[float | None, float | None, float | None]:
    c = meta.get("coords")
    if not isinstance(c, dict):
        return None, None, None
    ra, dec, mjd = c.get("ra_deg"), c.get("dec_deg"), c.get("epoch_mjd")
    try:
        ra_f = float(ra) if ra is not None else None
        dec_f = float(dec) if dec is not None else None
        mjd_f = float(mjd) if mjd is not None else None
    except (TypeError, ValueError, OverflowError):
        return None, None, None
    if ra_f is not None and dec_f is not None:
        if not (0.0 <= ra_f <= 360.0 and -90.0 <= dec_f <= 90.0):
            return None, None, mjd_f
    return ra_f, dec_f, mjd_f


def is_moving_entry(meta: dict[str, Any]) -> bool:
    return meta.get("moving") is True


def _add_id_tokens(out: set[str], raw: Any, key_hint: str = "") -> None:
    if raw is None:
        return
    if isinstance(raw, list):
        for item in raw:
            _add_id_tokens(out, item, key_hint)
        return
    if isinstance(raw, dict):
        for k, v in raw.items():
            _add_id_tokens(out, v, str(k))
        return
    s = str(raw).strip()
    if not s or s.lower() in {"null", "none", "tbd", "n/a", "unknown"}:
        return
    norm = re.sub(r"\s+", " ", s).upper()
    out.add(norm)
    bare = KNOWN_ID_PREFIX_RE.sub("", norm).strip()
    # Avoid colliding short generic numbers like "1" or "42" across unrelated namespaces
    if bare and bare != norm and len(bare) >= 5:
        out.add(bare)
    if key_hint and key_hint.lower() not in {"other", "aliases", "ids"}:
        kh = re.sub(r"[^A-Z0-9]+", " ", key_hint.upper()).strip()
        if kh and not norm.startswith(kh):
            out.add(f"{kh} {norm}")


def extract_identifiers(meta: dict[str, Any]) -> set[str]:
    """Open-ended identifier extractor: accepts any list, dict, or string under `identifiers`."""
    out: set[str] = set()
    _add_id_tokens(out, meta.get("identifiers"))
    return out


def http_get_text(url: str, timeout: int = 15) -> str:
    req = urllib.request.Request(url, headers=UA)
    with urllib.request.urlopen(req, timeout=timeout, context=SSL_CTX) as resp:
        return resp.read().decode("utf-8", errors="replace")


def parse_csv_rows(txt: str) -> list[list[str]]:
    return [row for row in csv.reader(io.StringIO(txt.strip())) if row]


def _norm_id_for_match(s: str) -> str:
    return re.sub(r"\s+", " ", s.strip()).upper()


def check_simbad(
    ra: float,
    dec: float,
    rad_as: float = 30.0,
    declared_ids: set[str] | None = None,
    host_star_claim: bool = False,
) -> tuple[str, str]:
    adql = (
        f"SELECT TOP 101 main_id, otype, ra, dec "
        f"FROM basic "
        f"WHERE CONTAINS(POINT('ICRS', ra, dec), CIRCLE('ICRS', {ra:.6f}, {dec:.6f}, {rad_as/3600.0:.6f})) = 1"
    )
    qs = urllib.parse.urlencode({"REQUEST": "doQuery", "LANG": "ADQL", "FORMAT": "csv", "QUERY": adql})
    endpoints = [
        "https://simbad.cfa.harvard.edu/simbad/sim-tap/sync?",
        "https://simbad.cds.unistra.fr/simbad/sim-tap/sync?",
    ]
    declared = declared_ids or set()
    last_err = ""
    for base in endpoints:
        try:
            txt = http_get_text(base + qs, timeout=14)
            rows = parse_csv_rows(txt)
            if not rows or rows[0][0].lstrip().startswith("<") or "main_id" not in ",".join(rows[0]).lower():
                last_err = "non-CSV / error response from SIMBAD TAP"
                continue
            if len(rows) == 1:
                return "CLEAR", f"0 SIMBAD objects within {rad_as:.0f}\""
            hits: list[tuple[float, str, str, str]] = []
            for p in rows[1:]:
                if len(p) >= 4 and p[2] and p[3]:
                    sep = ang_sep_arcsec(ra, dec, float(p[2]), float(p[3]))
                    mid = re.sub(r"\s+", " ", p[0].strip())
                    otype = p[1].strip()
                    hits.append((sep, mid, otype, f"{mid} ({otype}) @ {sep:.1f}\""))
            hits.sort()
            if len(hits) != len(rows) - 1:
                last_err = "incomplete SIMBAD rows"
                continue
            summary = "; ".join(h[3] for h in hits[:3])
            companions = [
                h for h in hits
                if h[2] in SIMBAD_COMPANION_OTYPES or any(tok in h[2] for tok in ("BH", "SB*", "EB*", "XB", "Pl"))
            ]
            if companions and companions[0] not in hits[:3]:
                summary += "; " + companions[0][3]
            closest_is_declared = bool(
                hits
                and (
                    _norm_id_for_match(hits[0][1]) in declared
                    or _norm_id_for_match(hits[0][1].lstrip("* ")) in declared
                )
            )
            # A nearby source alone does not identify the host. Require a stellar
            # class plus a matching ID or close positional agreement.
            stellar = "*" in hits[0][2]
            likely_host = closest_is_declared or (host_star_claim and hits[0][0] <= 1.0)
            if stellar and likely_host and not companions and len(hits) <= 100:
                return "HOST_CATALOGUED", f"{summary} (stellar match; no companion type in returned rows)"
            return "MATCH_FOUND", summary
        except Exception as exc:
            last_err = str(exc)[:80]
    return "UNAVAILABLE", f"SIMBAD timeout/error: {last_err}"


def check_ned(ra: float, dec: float, rad_as: float = 30.0) -> tuple[str, str]:
    adql = (
        f"SELECT TOP 5 prefname, prefphytype, ra, dec, z "
        f"FROM NEDTAP.objdir "
        f"WHERE CONTAINS(POINT('J2000', ra, dec), CIRCLE('J2000', {ra:.6f}, {dec:.6f}, {rad_as/3600.0:.6f})) = 1"
    )
    url = "https://ned.ipac.caltech.edu/tap/sync?" + urllib.parse.urlencode(
        {"REQUEST": "doQuery", "LANG": "ADQL", "FORMAT": "csv", "QUERY": adql}
    )
    try:
        txt = http_get_text(url, timeout=14)
        rows = parse_csv_rows(txt)
        if not rows or rows[0][0].lstrip().startswith("<") or "prefname" not in ",".join(rows[0]).lower():
            return "UNAVAILABLE", "non-CSV / error response from NED TAP"
        if len(rows) == 1:
            return "CLEAR", f"0 NED extragalactic objects within {rad_as:.0f}\""
        hits = []
        for p in rows[1:]:
            if len(p) >= 4 and p[2] and p[3]:
                sep = ang_sep_arcsec(ra, dec, float(p[2]), float(p[3]))
                ztxt = f", z={float(p[4]):.3f}" if len(p) >= 5 and p[4] else ""
                ptype = p[1].strip() or "Extragalactic"
                hits.append((sep, f"{p[0].strip()} ({ptype}{ztxt}) @ {sep:.1f}\""))
        hits.sort()
        return "MATCH_FOUND", "; ".join(h[1] for h in hits[:3])
    except Exception as exc:
        return "UNAVAILABLE", f"NED timeout/error: {str(exc)[:80]}"


def check_gaia_dr3(
    ra: float,
    dec: float,
    rad_as: float = 15.0,
    gaia_ids: list[int] | None = None,
    host_star_claim: bool = False,
) -> tuple[str, str]:
    adql = (
        f"SELECT TOP 5 source_id, ra, dec, phot_g_mean_mag "
        f"FROM gaiadr3.gaia_source "
        f"WHERE 1=CONTAINS(POINT('ICRS', ra, dec), CIRCLE('ICRS', {ra:.6f}, {dec:.6f}, {rad_as/3600.0:.6f})) "
        f"ORDER BY phot_g_mean_mag ASC"
    )
    url = "https://gea.esac.esa.int/tap-server/tap/sync?" + urllib.parse.urlencode(
        {"REQUEST": "doQuery", "LANG": "ADQL", "FORMAT": "csv", "QUERY": adql}
    )
    declared_gaia = {str(g) for g in (gaia_ids or [])}
    try:
        txt = http_get_text(url, timeout=14)
        rows = parse_csv_rows(txt)
        if not rows or rows[0][0].lstrip().startswith("<") or "source_id" not in ",".join(rows[0]).lower():
            return "UNAVAILABLE", "non-CSV / error response from Gaia DR3 TAP"
        if len(rows) == 1:
            return "CLEAR", f"0 Gaia DR3 sources within {rad_as:.0f}\""
        hits: list[tuple[float, str, str]] = []
        for p in rows[1:]:
            if len(p) >= 4 and p[1] and p[2]:
                sep = ang_sep_arcsec(ra, dec, float(p[1]), float(p[2]))
                gmag = f"G={float(p[3]):.2f}" if p[3] else "G=?"
                sid = p[0].strip()
                hits.append((sep, sid, f"Gaia DR3 {sid} ({gmag}) @ {sep:.1f}\""))
        hits.sort()
        summary = "; ".join(h[2] for h in hits[:3])
        if (host_star_claim and hits and hits[0][0] <= 1.0) or any(h[1] in declared_gaia for h in hits[:3]):
            return "HOST_CATALOGUED", f"{summary} (catalogued host star; see NSS/BH tables below for companion claims)"
        return "MATCH_FOUND", summary
    except Exception as exc:
        return "UNAVAILABLE", f"Gaia DR3 timeout/error: {str(exc)[:80]}"


def check_gaia_dr4_bh(
    ra: float,
    dec: float,
    rad_as: float = 20.0,
    gaia_ids: list[int] | None = None,
) -> tuple[str, str]:
    where_parts = [
        f"1=CONTAINS(POINT('ICRS', ra, dec), CIRCLE('ICRS', {ra:.6f}, {dec:.6f}, {rad_as/3600.0:.6f}))"
    ]
    if gaia_ids:
        id_list = ", ".join(str(g) for g in gaia_ids[:4])
        where_parts.append(f"source_id IN ({id_list})")
    adql = (
        "SELECT TOP 5 source_id, gaia_black_hole_name, gaia_black_hole_candidate_id, "
        "period, m2, confidence_level, ra, dec "
        "FROM gaiadr4.bh_two_body_orbit "
        f"WHERE {' OR '.join(where_parts)}"
    )
    url = "https://gea.esac.esa.int/tap-server/tap/sync?" + urllib.parse.urlencode(
        {"REQUEST": "doQuery", "LANG": "ADQL", "FORMAT": "csv", "QUERY": adql}
    )
    try:
        txt = http_get_text(url, timeout=14)
        rows = parse_csv_rows(txt)
        if not rows or rows[0][0].lstrip().startswith("<") or "source_id" not in ",".join(rows[0]).lower():
            return "UNAVAILABLE", "non-CSV / error response from Gaia DR4 BH TAP"
        if len(rows) == 1:
            return "CLEAR", f"0 of 126 Gaia DR4 BH candidates (`gaiadr4.bh_two_body_orbit`) within {rad_as:.0f}\""
        hits = []
        for p in rows[1:]:
            if len(p) >= 8:
                sid = p[0].strip()
                bh_name = p[1].strip() or p[2].strip() or f"Gaia DR4 {sid}"
                per = f"P={float(p[3]):.1f}d" if p[3] else ""
                m2 = f"M2={float(p[4]):.2f}Msun" if p[4] else ""
                conf = f"conf={p[5].strip()}" if p[5].strip() else ""
                sep = ang_sep_arcsec(ra, dec, float(p[6]), float(p[7])) if p[6] and p[7] else 0.0
                bits = ", ".join(x for x in (per, m2, conf) if x)
                hits.append((sep, f"{bh_name} ({bits}) @ {sep:.1f}\""))
        hits.sort()
        return "MATCH_FOUND", "; ".join(h[1] for h in hits[:3])
    except Exception as exc:
        return "UNAVAILABLE", f"Gaia DR4 BH TAP error: {str(exc)[:80]}"


def check_gaia_nss_orbits(
    ra: float,
    dec: float,
    rad_as: float = 15.0,
    gaia_ids: list[int] | None = None,
) -> tuple[str, str]:
    """Query both Gaia DR3 and Gaia DR4 NSS two-body orbit tables for known binary/orbital solutions."""
    id_clause = f" OR source_id IN ({', '.join(str(g) for g in gaia_ids[:4])})" if gaia_ids else ""
    cone = f"1=CONTAINS(POINT('ICRS', ra, dec), CIRCLE('ICRS', {ra:.6f}, {dec:.6f}, {rad_as/3600.0:.6f}))"
    queries = [
        (
            "DR3",
            f"SELECT TOP 4 source_id, nss_solution_type, period, significance, ra, dec "
            f"FROM gaiadr3.nss_two_body_orbit WHERE {cone}{id_clause}",
        ),
        (
            "DR4",
            f"SELECT TOP 4 source_id, solution_type, period, significance, ra, dec "
            f"FROM gaiadr4.nss_two_body_orbit WHERE {cone}{id_clause}",
        ),
    ]
    hits: list[tuple[float, str]] = []
    ok_tables: list[str] = []
    errs: list[str] = []
    for tag, adql in queries:
        url = "https://gea.esac.esa.int/tap-server/tap/sync?" + urllib.parse.urlencode(
            {"REQUEST": "doQuery", "LANG": "ADQL", "FORMAT": "csv", "QUERY": adql}
        )
        try:
            txt = http_get_text(url, timeout=14)
            rows = parse_csv_rows(txt)
            if not rows or rows[0][0].lstrip().startswith("<") or "source_id" not in ",".join(rows[0]).lower():
                errs.append(f"{tag}: bad TAP response")
                continue
            ok_tables.append(tag)
            for p in rows[1:]:
                if len(p) >= 6:
                    sid = p[0].strip()
                    stype = p[1].strip() or "NSS"
                    per = f"P={float(p[2]):.1f}d" if p[2] else ""
                    sig = f"sig={float(p[3]):.1f}" if p[3] else ""
                    sep = ang_sep_arcsec(ra, dec, float(p[4]), float(p[5])) if p[4] and p[5] else 0.0
                    meta_s = ", ".join(x for x in (stype, per, sig) if x)
                    hits.append((sep, f"{tag} {sid} ({meta_s}) @ {sep:.1f}\""))
        except Exception as exc:
            errs.append(f"{tag}: {str(exc)[:45]}")
    if not ok_tables:
        return "UNAVAILABLE", "; ".join(errs)
    if not hits:
        note = f" ({'; '.join(errs)})" if errs else ""
        return "CLEAR", f"0 Gaia {'/'.join(ok_tables)} NSS two-body orbits within {rad_as:.0f}\"{note}"
    hits.sort()
    return "MATCH_FOUND", "; ".join(h[1] for h in hits[:4])


def check_gaia_dr4_exoplanets(
    ra: float,
    dec: float,
    rad_as: float = 15.0,
    gaia_ids: list[int] | None = None,
) -> tuple[str, str]:
    """Fast 2-step lookup in gaiadr4.gaia_exoplanet_candidates (9,595 candidates) via source_id index."""
    sids = set(gaia_ids or [])
    try:
        # Resolve nearby Gaia DR4 source_ids (indexed spatial query, <0.4s)
        cone_adql = (
            f"SELECT TOP 101 source_id, ra, dec FROM gaiadr4.gaia_source "
            f"WHERE 1=CONTAINS(POINT('ICRS', ra, dec), CIRCLE('ICRS', {ra:.6f}, {dec:.6f}, {rad_as/3600.0:.6f}))"
        )
        cone_url = "https://gea.esac.esa.int/tap-server/tap/sync?" + urllib.parse.urlencode(
            {"REQUEST": "doQuery", "LANG": "ADQL", "FORMAT": "csv", "QUERY": cone_adql}
        )
        ctxt = http_get_text(cone_url, timeout=12)
        crows = parse_csv_rows(ctxt)
        sep_by_id: dict[str, float] = {}
        if not crows or [col.strip().lower() for col in crows[0]] != ["source_id", "ra", "dec"]:
            return "UNAVAILABLE", "invalid Gaia DR4 source response"
        for row in crows[1:]:
            if len(row) != 3 or not row[0].strip().isdigit():
                return "UNAVAILABLE", "incomplete Gaia DR4 source row"
            sid, src_ra, src_dec = int(row[0]), float(row[1]), float(row[2])
            if not (0 <= src_ra <= 360 and -90 <= src_dec <= 90):
                return "UNAVAILABLE", "invalid Gaia DR4 source position"
            sids.add(sid)
            sep_by_id[str(sid)] = ang_sep_arcsec(ra, dec, src_ra, src_dec)
        # Limit the GET query size without reporting a partial search as clear.
        if len(crows) > 101 or len(sids) > 100:
            return "UNAVAILABLE", "Gaia DR4 search exceeds 100 sources; check manually"
        if not sids:
            return "CLEAR", f"0 Gaia DR4 sources / exoplanet candidates within {rad_as:.0f}\""
        id_list = ", ".join(str(g) for g in sorted(sids))
        adql = (
            "SELECT TOP 5 source_id, gaia_candidate_id, gaia_confirmed_id, solution_type "
            f"FROM gaiadr4.gaia_exoplanet_candidates WHERE source_id IN ({id_list})"
        )
        url = "https://gea.esac.esa.int/tap-server/tap/sync?" + urllib.parse.urlencode(
            {"REQUEST": "doQuery", "LANG": "ADQL", "FORMAT": "csv", "QUERY": adql}
        )
        txt = http_get_text(url, timeout=12)
        rows = parse_csv_rows(txt)
        columns = ["source_id", "gaia_candidate_id", "gaia_confirmed_id", "solution_type"]
        if not rows or [col.strip().lower() for col in rows[0]] != columns:
            return "UNAVAILABLE", "invalid Gaia DR4 exoplanet response"
        if any(len(row) != 4 or int(row[0]) not in sids for row in rows[1:]):
            return "UNAVAILABLE", "invalid Gaia DR4 exoplanet row"
        if len(rows) == 1:
            return "CLEAR", f"0 of 9,595 Gaia DR4 exoplanet candidates within {rad_as:.0f}\""
        hits = []
        for p in rows[1:]:
            if len(p) >= 4:
                sid = p[0].strip()
                cid = p[2].strip() or p[1].strip() or f"Gaia DR4 {sid}"
                stype = p[3].strip()
                sep = sep_by_id.get(sid)
                position = f" @ {sep:.1f} arcsec" if sep is not None else " (declared ID)"
                hits.append((sep if sep is not None else math.inf, f"{cid} ({stype}){position}"))
        hits.sort()
        return "MATCH_FOUND", "; ".join(h[1] for h in hits[:3])
    except Exception as exc:
        return "UNAVAILABLE", f"Gaia DR4 exoplanets TAP error: {str(exc)[:80]}"


def check_literature_openalex(queries: list[str]) -> tuple[str, str]:
    """Query OpenAlex (indexes arXiv + ApJ/MNRAS/A&A) for exact object designation mentions."""
    if not queries:
        return "SKIPPED", "no standard catalog designation in `identifiers` to search"
    hits: list[str] = []
    searched: list[str] = []
    for term in queries[:2]:
        u = "https://api.openalex.org/works?" + urllib.parse.urlencode({
            "search": f'"{term}"',
            "per-page": "3",
            "select": "title,publication_year,doi",
        })
        try:
            txt = http_get_text(u, timeout=10)
            data = json.loads(txt)
            cnt = int(data.get("meta", {}).get("count") or 0)
            searched.append(f"`{term}`")
            if cnt > 0:
                titles = []
                for w in (data.get("results") or [])[:2]:
                    yr = w.get("publication_year") or "?"
                    t = str(w.get("title") or "Untitled").strip()
                    if len(t) > 68:
                        t = t[:65] + "…"
                    titles.append(f"\"{t}\" ({yr})")
                hits.append(f"{cnt} paper(s) for `{term}`: {'; '.join(titles)}")
        except Exception as exc:
            return "UNAVAILABLE", f"OpenAlex error for `{term}`: {str(exc)[:70]}"
    if not hits:
        return "CLEAR", f"0 indexed works in OpenAlex/arXiv for exact phrase {', '.join(searched)}"
    return "MATCH_FOUND", " | ".join(hits)


def check_alerce_ztf(ra: float, dec: float, rad_as: float = 15.0) -> tuple[str, str]:
    url = "https://api.alerce.online/ztf/v1/objects/?" + urllib.parse.urlencode(
        {"ra": f"{ra:.6f}", "dec": f"{dec:.6f}", "radius": f"{rad_as:.1f}", "page_size": "5"}
    )
    try:
        txt = http_get_text(url, timeout=12)
        obj = json.loads(txt)
        items = obj.get("items")
        if not isinstance(items, list):
            return "UNAVAILABLE", "unexpected JSON from ALeRCE"
        if not items:
            return "CLEAR", f"0 ZTF/ALeRCE alert objects within {rad_as:.0f}\""
        hits = []
        for it in items:
            oid = it.get("oid", "?")
            mra, mdec = it.get("meanra"), it.get("meandec")
            ndet = it.get("ndet", "?")
            cls = it.get("class") or ("stellar" if it.get("stellar") else "transient/var")
            if mra is not None and mdec is not None:
                sep = ang_sep_arcsec(ra, dec, float(mra), float(mdec))
                hits.append((sep, f"{oid} ({cls}, ndet={ndet}) @ {sep:.1f}\""))
            else:
                hits.append((999.0, f"{oid} ({cls}, ndet={ndet})"))
        hits.sort()
        return "MATCH_FOUND", "; ".join(h[1] for h in hits[:3])
    except Exception as exc:
        return "UNAVAILABLE", f"ALeRCE timeout/error: {str(exc)[:80]}"


def check_vsx_variables(ra: float, dec: float, rad_as: float = 20.0) -> tuple[str, str]:
    qs = urllib.parse.urlencode({
        "-source": "B/vsx/vsx",
        "-c": f"{ra:.6f} {dec:+.6f}",
        "-c.rs": f"{rad_as:.1f}",
        "-out": "Name,Type,Period,RAJ2000,DEJ2000",
        "-out.max": "5",
    })
    endpoints = [
        "https://vizier.cfa.harvard.edu/viz-bin/asu-tsv?",
        "https://vizier.cds.unistra.fr/viz-bin/asu-tsv?",
    ]
    last_err = ""
    for base in endpoints:
        try:
            txt = http_get_text(base + qs, timeout=12)
            if "VizieR" not in txt and "RAJ2000" not in txt:
                last_err = "unexpected VizieR response"
                continue
            data_lines = [
                ln for ln in txt.splitlines()
                if ln.strip() and not ln.startswith("#") and not ln.startswith("-")
            ]
            # Strip header + units lines (first two non-comment lines after VizieR header)
            hits = []
            for ln in data_lines:
                p = [x.strip() for x in ln.split("\t")]
                if len(p) >= 5:
                    try:
                        vra, vdec = float(p[3]), float(p[4])
                    except ValueError:
                        continue
                    sep = ang_sep_arcsec(ra, dec, vra, vdec)
                    per = f", P={float(p[2]):.3f}d" if p[2] else ""
                    hits.append((sep, f"{p[0]} ({p[1]}{per}) @ {sep:.1f}\""))
            if not hits:
                return "CLEAR", f"0 AAVSO VSX variables within {rad_as:.0f}\""
            hits.sort()
            return "MATCH_FOUND", "; ".join(h[1] for h in hits[:3])
        except Exception as exc:
            last_err = str(exc)[:80]
    return "UNAVAILABLE", f"VizieR VSX timeout/error: {last_err}"


def check_nasa_exoplanets(ra: float, dec: float, rad_as: float = 30.0) -> tuple[str, str]:
    deg = rad_as / 3600.0
    cosd = max(0.05, math.cos(math.radians(dec)))
    dra = deg / cosd
    adql = (
        f"select pl_name, hostname, ra, dec, pl_orbper from pscomppars "
        f"where ra between {ra-dra:.6f} and {ra+dra:.6f} "
        f"and dec between {dec-deg:.6f} and {dec+deg:.6f}"
    )
    url = "https://exoplanetarchive.ipac.caltech.edu/TAP/sync?" + urllib.parse.urlencode(
        {"query": adql, "format": "csv"}
    )
    try:
        txt = http_get_text(url, timeout=14)
        rows = parse_csv_rows(txt)
        if not rows or rows[0][0].lstrip().startswith("<") or "pl_name" not in ",".join(rows[0]).lower():
            return "UNAVAILABLE", "non-CSV / error response from NASA Exoplanet Archive"
        hits = []
        for p in rows[1:]:
            if len(p) >= 4 and p[2] and p[3]:
                sep = ang_sep_arcsec(ra, dec, float(p[2]), float(p[3]))
                if sep <= rad_as:
                    per = f"P={float(p[4]):.2f}d" if len(p) >= 5 and p[4] else ""
                    hits.append((sep, f"{p[0].strip()} {per} @ {sep:.1f}\"".strip()))
        if not hits:
            return "CLEAR", f"0 confirmed exoplanets within {rad_as:.0f}\""
        hits.sort()
        return "MATCH_FOUND", "; ".join(h[1] for h in hits[:4])
    except Exception as exc:
        return "UNAVAILABLE", f"Exoplanet Archive timeout/error: {str(exc)[:80]}"


def check_skybot(ra: float, dec: float, epoch_mjd: float, rad_am: float = 10.0) -> tuple[str, str]:
    jd = epoch_mjd + 2400000.5
    url = (
        "https://ssp.imcce.fr/webservices/skybot/api/conesearch.php?"
        + urllib.parse.urlencode({
            "-ep": f"{jd:.5f}",
            "-ra": f"{ra:.6f}",
            "-dec": f"{dec:.6f}",
            "-rd": f"{rad_am/60.0:.4f}",
            "-mime": "text",
            "-output": "basic",
            "-loc": "500",
        })
    )
    try:
        txt = http_get_text(url, timeout=18)
        if not txt.strip() or "<html" in txt.lower():
            return "UNAVAILABLE", "SkyBoT returned an error/non-table response"
        if "Flag: 0" in txt or "No solar system object was found" in txt:
            return "CLEAR", f"0 known Solar System bodies within {rad_am:.0f}' at MJD {epoch_mjd:.2f}"
        hits = []
        saw_header = False
        for ln in txt.splitlines():
            s = ln.strip()
            if not s:
                continue
            if s.startswith("#"):
                if "Num" in s and "|" in s:
                    saw_header = True
                continue
            if "|" in s:
                p = [x.strip() for x in s.split("|")]
                # Format: Num | Name | RA(h) | DE(deg) | Class | Mv | Err(arcsec) | d(arcsec) | ...
                if len(p) >= 8:
                    try:
                        sep = float(p[7])
                    except ValueError:
                        continue
                    label = f"{p[0]} {p[1]}".strip() if p[0] != "-" else p[1]
                    hits.append((sep, f"{label} ({p[4]}, V={p[5]}) @ {sep:.1f}\""))
        if not saw_header and not hits:
            return "UNAVAILABLE", "SkyBoT response format unrecognized (did not assume 0 matches)"
        if not hits:
            return "CLEAR", f"0 known Solar System bodies within {rad_am:.0f}' at MJD {epoch_mjd:.2f}"
        hits.sort()
        return "MATCH_FOUND", "; ".join(h[1] for h in hits[:4])
    except Exception as exc:
        return "UNAVAILABLE", f"SkyBoT timeout/error: {str(exc)[:80]}"


def run_external_checks(
    ra: float,
    dec: float,
    mjd: float | None,
    moving: bool,
    meta: dict[str, Any],
) -> list[tuple[str, str, str]]:
    declared_ids = extract_identifiers(meta)
    name_s = str(meta.get("name") or "").strip()
    if name_s:
        _add_id_tokens(declared_ids, name_s)
    host_claim = is_host_star_finding(meta)
    gaia_ids = extract_gaia_source_ids(meta)
    lit_queries = extract_literature_queries(meta)

    ned_rad = 6.0 if host_claim else 15.0
    tasks: list[tuple[str, Any]] = [
        ("SIMBAD (host / object class)", lambda: check_simbad(ra, dec, 30.0, declared_ids, host_claim)),
        ("Gaia DR3 (all-sky star / blend)", lambda: check_gaia_dr3(ra, dec, 15.0, gaia_ids, host_claim)),
        ("Gaia DR4 BH candidates (126)", lambda: check_gaia_dr4_bh(ra, dec, 20.0, gaia_ids)),
        ("Gaia DR3 & DR4 NSS orbits", lambda: check_gaia_nss_orbits(ra, dec, 15.0, gaia_ids)),
        ("Gaia DR4 exoplanets (9,595)", lambda: check_gaia_dr4_exoplanets(ra, dec, 15.0, gaia_ids)),
        ("NASA Exoplanet Archive", lambda: check_nasa_exoplanets(ra, dec, 30.0)),
        ("AAVSO VSX (variable stars)", lambda: check_vsx_variables(ra, dec, 20.0)),
        ("ALeRCE / ZTF (transients/alerts)", lambda: check_alerce_ztf(ra, dec, 15.0)),
        ("NED (extragalactic / lenses / AGN)", lambda: check_ned(ra, dec, ned_rad)),
        ("Literature (OpenAlex / arXiv)", lambda: check_literature_openalex(lit_queries)),
    ]
    skybot_note: tuple[str, str, str] | None = None
    if moving:
        if mjd is not None:
            tasks.append(("IMCCE SkyBoT (Solar System at epoch)", lambda: check_skybot(ra, dec, mjd, 10.0)))
        else:
            skybot_note = ("IMCCE SkyBoT (Solar System at epoch)", "WARN", "`moving: true` but `coords.epoch_mjd` not set")
    else:
        skybot_note = ("IMCCE SkyBoT (Solar System at epoch)", "SKIPPED", "stationary entry (`moving: false`)")

    results: dict[str, tuple[str, str]] = {}
    with concurrent.futures.ThreadPoolExecutor(max_workers=min(8, len(tasks))) as pool:
        futs = {pool.submit(fn): label for label, fn in tasks}
        for fut in concurrent.futures.as_completed(futs):
            label = futs[fut]
            try:
                results[label] = fut.result()
            except Exception as exc:
                results[label] = ("UNAVAILABLE", f"check crashed: {str(exc)[:80]}")

    rows = [(label, *results[label]) for label, _ in tasks]
    if skybot_note is not None:
        rows.append(skybot_note)
    return rows


def check_hygiene(paths: list[pathlib.Path]) -> list[str]:
    errs: list[str] = []
    for p in paths:
        if not p.exists():
            continue
        if p.suffix.lower() in FORBIDDEN_EXTS:
            errs.append(f"`{p}`: forbidden bulk/binary file type `{p.suffix}`")
            continue
        size = p.stat().st_size
        ext = p.suffix.lower()
        if ext in ALLOWED_IMAGE_EXTS:
            if size > MAX_IMAGE_BYTES:
                errs.append(
                    f"`{p}`: image size {size/1024:.0f} KB exceeds 150 KB cutout limit "
                    f"(compress to 512x512 WebP q=82 or JPEG q=85 for public git scale)"
                )
            continue
        if size > MAX_FILE_BYTES:
            errs.append(f"`{p}`: file size {size/1024:.0f} KB exceeds 500 KB limit (commit pointers/checksums, not raw data)")
            continue
        txt = p.read_text(encoding="utf-8", errors="replace")
        for rx, label in SECRET_PATTERNS:
            if rx.search(txt):
                errs.append(f"`{p}`: possible leaked {label}")
        for rx in LOCAL_PATH_PATTERNS:
            m = rx.search(txt)
            if m:
                errs.append(f"`{p}`: contains local machine path `{m.group(0)}...`")
    return errs


@dataclass
class Finding:
    path: pathlib.Path
    rel: pathlib.Path
    meta: dict[str, Any]
    identifiers: set[str]
    coords: tuple[float | None, float | None, float | None]


def load_all_findings(parse) -> list[Finding]:
    entries = []
    for p in sorted(FINDINGS_DIR.glob("*.md")):
        if p.name.startswith("_"):
            continue
        path = p.resolve()
        meta, _, err = parse(path)
        if meta and not err:
            entries.append(Finding(path, p.relative_to(REPO_ROOT), meta,
                                   extract_identifiers(meta), extract_coords(meta)))
    return entries


def check_internal_dupes(meta: dict[str, Any], others: list[Finding]) -> list[str]:
    flags: list[str] = []
    tid = str(meta.get("id") or "").strip().lower()
    t_ids = extract_identifiers(meta)
    t_ra, t_dec, t_mjd = extract_coords(meta)
    t_mov = is_moving_entry(meta)

    for other in others:
        ometa, rel = other.meta, other.rel
        oid = str(ometa.get("id") or "").strip().lower()
        if tid and oid and tid == oid:
            flags.append(f"duplicate `id: {meta.get('id')}` already used in `{rel}`")

        # Open-ended cross-domain identifier overlap
        shared = sorted(t_ids & other.identifiers)
        is_wd = ometa.get("withdrawn") is True or str(ometa.get("status") or "").lower() == "withdrawn"
        okey = f"`{ometa.get('kind')}`" + (", `withdrawn`" if is_wd else "")
        if shared:
            flags.append(
                f"shared identifier(s) `{', '.join(shared[:3])}` with `{rel}` ({okey})"
            )

        # Spatial cone overlap
        o_ra, o_dec, o_mjd = other.coords
        if t_ra is not None and t_dec is not None and o_ra is not None and o_dec is not None:
            o_mov = is_moving_entry(ometa)
            thresh_as = 7200.0 if (t_mov or o_mov) else 60.0
            # A declination difference alone can rule out distant pairs.
            if abs(t_dec - o_dec) * 3600 > thresh_as + 1e-8:
                continue
            sep_as = ang_sep_arcsec(t_ra, t_dec, o_ra, o_dec)
            if sep_as <= thresh_as:
                dt_note = f", Δt={abs(t_mjd - o_mjd):.1f}d" if (t_mjd is not None and o_mjd is not None) else ""
                sep_str = f"{sep_as/60.0:.2f}'" if sep_as >= 120.0 else f"{sep_as:.1f}\""
                flags.append(
                    f"sky proximity {sep_str} to `{rel}` (`{ometa.get('id')}`, {okey}{dt_note})"
                )
    return flags


def main() -> int:
    ap = argparse.ArgumentParser(description="Validate skydex findings and flag cross-domain duplicates.")
    ap.add_argument("files", nargs="*", help="Changed finding/data files to check (defaults to all findings/*.md)")
    ap.add_argument("--offline", action="store_true", help="Skip external catalog lookups (hygiene + internal dedup only)")
    ap.add_argument("--summary", help="Optional path to write a Markdown summary table (e.g. $GITHUB_STEP_SUMMARY)")
    args = ap.parse_args()

    if args.files:
        paths = [pathlib.Path(f) for f in args.files]
    else:
        paths = [p for p in sorted(FINDINGS_DIR.glob("*.md")) if not p.name.startswith("_")]
        fup_dir = FINDINGS_DIR / "followups"
        if fup_dir.is_dir():
            for fp in sorted(fup_dir.glob("*/*.md")):
                if not fp.name.startswith("_") and not fp.parent.name.startswith("_"):
                    paths.append(fp)

    if not paths:
        print("No finding files to check.")
        return 0

    # Scope cached YAML to this invocation. Follow-up-only checks need no index.
    parse = cache(parse_frontmatter)
    catalog = None
    hard_errors = check_hygiene(paths)
    md_lines = ["## skydex check summary", ""]

    for p in paths:
        if not p.exists():
            continue
        rel = p.relative_to(REPO_ROOT) if p.is_relative_to(REPO_ROOT) else p
        sha = hashlib.sha256(p.read_bytes()).hexdigest()[:16]

        rel_posix = rel.as_posix() if isinstance(rel, pathlib.Path) else str(rel).replace("\\", "/")
        fup_match = FOLLOWUP_MD_RE.match(rel_posix)
        if fup_match:
            error_count = len(hard_errors)
            dir_parent, file_slug = fup_match.group(1), fup_match.group(2)
            meta, body_txt, err = parse_frontmatter(p)
            if err or meta is None:
                hard_errors.append(f"`{rel}`: {err}")
                continue
            parent_id = str(meta.get("parent") or "").strip()
            fid = str(meta.get("id") or "").strip()
            title = str(meta.get("title") or "").strip()
            fkind = str(meta.get("kind") or "").strip().lower()
            author = str(meta.get("author") or "").strip()
            fdate = str(meta.get("date") or "").strip()
            summary = str(meta.get("summary") or "").strip()

            if not parent_id or parent_id != dir_parent:
                hard_errors.append(
                    f"`{rel}`: `parent` (`{parent_id or 'missing'}`) must match directory `{dir_parent}`"
                )
            elif not (FINDINGS_DIR / f"{parent_id}.md").is_file():
                hard_errors.append(
                    f"`{rel}`: parent finding `findings/{parent_id}.md` does not exist"
                )
            if not fid or fid in {"short-descriptive-slug", "example"} or not re.match(r"^[a-z0-9][a-z0-9._-]{1,79}$", fid):
                hard_errors.append(
                    f"`{rel}`: invalid `id` (`{fid or 'missing'}`; use lowercase letters, digits, `-`, `_`, `.`)"
                )
            elif fid != file_slug:
                hard_errors.append(
                    f"`{rel}`: `id: {fid}` must match filename `{file_slug}.md`"
                )
            if not title or len(title) < 8 or len(title) > 140 or "Concise headline" in title:
                hard_errors.append(
                    f"`{rel}`: `title` must be a concise headline (8-140 chars)"
                )
            if fkind not in VALID_FOLLOWUP_KINDS:
                hard_errors.append(
                    f"`{rel}`: `kind` (`{fkind or 'missing'}`) must be `follow-up` or `correction`"
                )
            if not author or "Your Name" in author or "@your-github-handle" in author:
                hard_errors.append(f"`{rel}`: missing or placeholder `author`")
            if not ISO_DATE_RE.match(fdate):
                hard_errors.append(f"`{rel}`: `date` (`{fdate or 'missing'}`) must be `YYYY-MM-DD`")
            else:
                try:
                    parsed_fd = dt.date.fromisoformat(fdate)
                    if parsed_fd > dt.date.today() + dt.timedelta(days=1):
                        hard_errors.append(f"`{rel}`: `date` (`{fdate}`) is in the future")
                except ValueError:
                    hard_errors.append(f"`{rel}`: invalid `date` (`{fdate}`)")
            if not summary or len(summary) < 24 or len(summary) > 280 or "One or two sentences summarizing" in summary:
                hard_errors.append(
                    f"`{rel}`: `summary` must be 24-280 chars summarizing concrete evidence/results"
                )

            ev_rows = meta.get("evidence") if isinstance(meta.get("evidence"), list) else []
            ev_chars = sum(
                len(str(r.get("value") or ""))
                for r in ev_rows
                if isinstance(r, dict)
            )
            substantive_len = len(summary) + ev_chars + len(body_txt.strip())
            if substantive_len < 60:
                hard_errors.append(
                    f"`{rel}`: follow-up has insufficient substantive content ({substantive_len} chars; minimum 60)"
                )

            # Validate optional attached cutout/figure assets under `images:` (same rules as main findings)
            fup_vdata = meta.get("viewer_data") if isinstance(meta.get("viewer_data"), dict) else {}
            fup_images = meta.get("images") if isinstance(meta.get("images"), dict) else {}
            fup_img_refs: list[tuple[str, str]] = []
            for img_field in ("cutout", "figure"):
                ref = str(fup_images.get(img_field) or fup_vdata.get(f"{img_field}_image") or "").strip()
                if ref:
                    fup_img_refs.append((f"images.{img_field}", ref))
            fup_raw_seq = fup_images.get("cutouts") or fup_vdata.get("cutout_images") or []
            if isinstance(fup_raw_seq, list):
                for idx, item in enumerate(fup_raw_seq):
                    if isinstance(item, str) and item.strip():
                        fup_img_refs.append((f"images.cutouts[{idx}]", item.strip()))
                    elif isinstance(item, dict):
                        ref = str(item.get("src") or item.get("url") or item.get("path") or "").strip()
                        if ref:
                            fup_img_refs.append((f"images.cutouts[{idx}]", ref))

            visual_errors = len(hard_errors)
            for img_label, img_ref in fup_img_refs:
                if not img_ref.startswith(("http://", "https://")):
                    img_path = (REPO_ROOT / img_ref.lstrip("./")).resolve()
                    if not img_path.is_relative_to(REPO_ROOT):
                        hard_errors.append(f"`{rel}`: `{img_label}` (`{img_ref}`) escapes repository root")
                    elif not img_path.exists():
                        hard_errors.append(f"`{rel}`: referenced `{img_label}` file `{img_ref}` not found in repo")
                    elif img_path.suffix.lower() not in ALLOWED_IMAGE_EXTS:
                        hard_errors.append(f"`{rel}`: `{img_label}` (`{img_ref}`) must be WebP, JPEG, PNG, or SVG")
                    elif img_path.stat().st_size > MAX_IMAGE_BYTES:
                        hard_errors.append(
                            f"`{rel}`: `{img_label}` (`{img_ref}`, {img_path.stat().st_size/1024:.0f} KB) exceeds 150 KB — "
                            f"compress to 512x512 WebP q=82 or JPEG q=85"
                        )

            fup_plot = meta.get("plot") or fup_vdata.get("plot")
            fup_visual_bits: list[str] = []
            if fup_plot is not None:
                series = fup_plot.get("series") if isinstance(fup_plot, dict) else None
                if not isinstance(series, list) or not series or not any(
                    isinstance(s, dict) and isinstance(s.get("points"), list) and len(s["points"]) > 0
                    for s in series
                ):
                    hard_errors.append(
                        f"`{rel}`: `plot` requires real numeric points under `plot.series[*].points`"
                    )
                else:
                    hard_errors.extend(check_plot_series(series, rel, "plot"))
                    hard_errors.extend(f"`{rel}`: {problem}" for problem in check_chart_source(meta, fup_plot)[0])
                    n_pts = sum(len(s.get("points", [])) for s in series if isinstance(s, dict) and isinstance(s.get("points"), list))
                    fup_visual_bits.append(f"plot ({len(series)} series, {n_pts} pts)")
            if fup_img_refs:
                fup_visual_bits.append(f"{len(fup_img_refs)} image(s)")

            visuals_ok = len(hard_errors) == visual_errors

            # Validate optional attached reproduction files under findings/followups/<parent>/code/<slug>/
            fup_repro = meta.get("reproduce") if isinstance(meta.get("reproduce"), dict) else {}
            fup_repro_files = fup_repro.get("files") if isinstance(fup_repro.get("files"), list) else []
            fup_local_paths: list[pathlib.Path] = []
            for idx, item in enumerate(fup_repro_files):
                ref = ""
                if isinstance(item, str):
                    ref = item.strip()
                elif isinstance(item, dict):
                    ref = str(item.get("path") or item.get("file") or item.get("url") or "").strip()
                if not ref or ref.startswith(("http://", "https://")):
                    continue
                code_path = (REPO_ROOT / ref.lstrip("./")).resolve()
                if not code_path.is_relative_to(REPO_ROOT):
                    hard_errors.append(f"`{rel}`: `reproduce.files[{idx}]` (`{ref}`) escapes repository root")
                    continue
                if not code_path.exists() or not code_path.is_file():
                    hard_errors.append(f"`{rel}`: referenced `reproduce.files[{idx}]` (`{ref}`) not found in repo")
                    continue
                fup_local_paths.append(code_path)
            fup_repro_detail = ""
            if fup_local_paths:
                fup_hyg = check_hygiene(fup_local_paths)
                hard_errors.extend(fup_hyg)
                tot_kb = sum(cp.stat().st_size for cp in fup_local_paths) / 1024.0
                fup_repro_detail = f"{len(fup_local_paths)} file(s) attached ({tot_kb:.0f} KB total)"

            md_lines.append(
                f"### Follow-up `{rel}` (`parent: {parent_id}`, `kind: {fkind}`, `sha256:{sha}…`)"
            )
            md_lines.append("")
            md_lines.append("| Check | Result | Detail |")
            md_lines.append("| --- | --- | --- |")
            if parent_id == dir_parent and (FINDINGS_DIR / f"{parent_id}.md").is_file():
                md_lines.append(f"| Parent finding | **CLEAR** | `findings/{parent_id}.md` verified |")
            status = "FAIL" if len(hard_errors) > error_count else "CLEAR"
            md_lines.append(f"| Follow-up schema | **{status}** | `{fkind}` by `{author}` ({len(ev_rows)} evidence row(s)) |")
            if fup_visual_bits:
                visual_status = "CLEAR" if visuals_ok else "FAIL"
                md_lines.append(f"| Visuals | **{visual_status}** | {', '.join(fup_visual_bits)} |")
            if fup_repro_detail:
                md_lines.append(f"| Code & calculations | **CLEAR** | {fup_repro_detail} |")
            md_lines.append("")
            continue

        is_finding_md = (
            p.suffix.lower() == ".md"
            and not p.name.startswith("_")
            and p.resolve().parent == FINDINGS_DIR.resolve()
        )
        if not is_finding_md:
            if p.suffix.lower() == ".psv" and _ades_sig is not None:
                try:
                    raw_psv = p.read_bytes()
                    if _ades_sig.has_ades_sig(raw_psv):
                        vres = _ades_sig.verify_psv_file(p, allow_online=not args.offline)
                        vst = vres.get("status", "")
                        if vst == "verified":
                            claims = ", ".join(vres.get("claims") or [])
                            md_lines.append(
                                f"- **Rubin SARC signed PSV** `{rel}` — **VERIFIED** "
                                f"(`{vres.get('key')}`, `{vres.get('signedAt')}`, `{claims}`, `sha256:{sha}…`)"
                            )
                            continue
                        if vst == "invalid":
                            hard_errors.append(
                                f"`{rel}`: invalid Rubin `X-ADES-SIG` signature ({vres.get('reason', 'verification failed')})"
                            )
                            md_lines.append(f"- **Rubin SARC signed PSV** `{rel}` — **INVALID** (`{vres.get('reason', '')}`)")
                            continue
                        md_lines.append(
                            f"- **Rubin SARC signed PSV** `{rel}` — **{vst.upper()}** "
                            f"({vres.get('reason', '')}, `sha256:{sha}…`)"
                        )
                        continue
                except Exception as exc:
                    hard_errors.append(f"`{rel}`: failed to inspect `X-ADES-SIG` signature ({exc})")
            md_lines.append(f"- **Data / code receipt** `{rel}` — `sha256:{sha}…`")
            continue

        target = p.resolve()
        meta, body, err = parse(target)
        if err or meta is None:
            hard_errors.append(f"`{rel}`: {err}")
            continue

        # Minimal universal identity fields (no status/wording policing, no restricted domain list)
        for req_key in ("id", "claim", "kind"):
            val = str(meta.get(req_key) or "").strip()
            if not val or val in {"unknown", "example-finding-001"}:
                hard_errors.append(f"`{rel}`: missing or placeholder `{req_key}`")

        disc = str(meta.get("discoverer") or "").strip()
        if not disc or "Your Name" in disc:
            hard_errors.append(f"`{rel}`: missing or placeholder `discoverer` (displayed at the top of `skydex.org/<id>`)")

        sdesc = str(meta.get("short_description") or "").strip()
        if not sdesc or "Plain-English one-liner" in sdesc:
            hard_errors.append(f"`{rel}`: missing `short_description` (plain-English one-liner shown under the title on the homescreen)")
        elif len(sdesc) > 120:
            hard_errors.append(f"`{rel}`: `short_description` is {len(sdesc)} chars (keep <= 120 chars)")

        coords = meta.get("coords")
        if coords is not None and not isinstance(coords, dict):
            hard_errors.append(f"`{rel}`: coords must be a mapping")
        if isinstance(coords, dict):
            for key, low, high in (("ra_deg", 0, 360), ("dec_deg", -90, 90)):
                value = coords.get(key)
                if value is not None and (not finite_number(value) or not low <= float(value) <= high):
                    hard_errors.append(f"`{rel}`: coords.{key} must be between {low} and {high}")
            if coords.get("epoch_mjd") is not None and not finite_number(coords["epoch_mjd"]):
                hard_errors.append(f"`{rel}`: coords.epoch_mjd must be finite")

        viewer = str(meta.get("viewer") or "").strip()
        viewer_check: tuple[str, str, str] | None = None
        vdata = meta.get("viewer_data") if isinstance(meta.get("viewer_data"), dict) else {}
        images = meta.get("images") if isinstance(meta.get("images"), dict) else {}

        # Validate any committed local cutout/figure assets referenced by the finding
        img_refs: list[tuple[str, str]] = []
        for img_field in ("cutout", "figure"):
            ref = str(images.get(img_field) or vdata.get(f"{img_field}_image") or "").strip()
            if ref:
                img_refs.append((f"images.{img_field}", ref))
        raw_seq = images.get("cutouts") or vdata.get("cutout_images") or []
        if isinstance(raw_seq, list):
            for idx, item in enumerate(raw_seq):
                if isinstance(item, str) and item.strip():
                    img_refs.append((f"images.cutouts[{idx}]", item.strip()))
                elif isinstance(item, dict):
                    ref = str(item.get("src") or item.get("url") or item.get("path") or "").strip()
                    if ref:
                        img_refs.append((f"images.cutouts[{idx}]", ref))

        for img_label, img_ref in img_refs:
            if not img_ref.startswith(("http://", "https://")):
                img_path = (REPO_ROOT / img_ref.lstrip("./")).resolve()
                if not img_path.exists():
                    hard_errors.append(f"`{rel}`: referenced `{img_label}` file `{img_ref}` not found in repo")
                elif img_path.suffix.lower() not in ALLOWED_IMAGE_EXTS:
                    hard_errors.append(f"`{rel}`: `{img_label}` (`{img_ref}`) must be WebP, JPEG, PNG, or SVG")
                elif img_path.stat().st_size > MAX_IMAGE_BYTES:
                    hard_errors.append(
                        f"`{rel}`: `{img_label}` (`{img_ref}`, {img_path.stat().st_size/1024:.0f} KB) exceeds 150 KB — "
                        f"compress to 512x512 WebP q=82 or JPEG q=85"
                    )

        # Validate any attached code / calculation / derived-table files under `reproduce.files`
        repro = meta.get("reproduce") if isinstance(meta.get("reproduce"), dict) else {}
        repro_check: tuple[str, str, str] | None = None
        raw_repro_files = repro.get("files") if isinstance(repro.get("files"), list) else []
        local_repro_paths: list[pathlib.Path] = []
        for idx, item in enumerate(raw_repro_files):
            ref = ""
            if isinstance(item, str):
                ref = item.strip()
            elif isinstance(item, dict):
                ref = str(item.get("path") or item.get("file") or item.get("url") or "").strip()
            if not ref or ref.startswith(("http://", "https://")):
                continue
            code_path = (REPO_ROOT / ref.lstrip("./")).resolve()
            if not code_path.is_relative_to(REPO_ROOT):
                hard_errors.append(f"`{rel}`: `reproduce.files[{idx}]` (`{ref}`) escapes repository root")
                continue
            if not code_path.exists() or not code_path.is_file():
                hard_errors.append(f"`{rel}`: referenced `reproduce.files[{idx}]` (`{ref}`) not found in repo")
                continue
            local_repro_paths.append(code_path)
        if local_repro_paths:
            repro_hygiene = check_hygiene(local_repro_paths)
            hard_errors.extend(repro_hygiene)
            total_kb = sum(cp.stat().st_size for cp in local_repro_paths) / 1024.0
            repro_check = (
                "Code & calculations",
                "FAIL" if repro_hygiene else "CLEAR",
                f"{len(local_repro_paths)} file(s) attached ({total_kb:.0f} KB total)",
            )
        elif repro.get("repo") or repro.get("external_repo"):
            repo_url = str(repro.get("repo") or repro.get("external_repo")).strip()
            repro_check = ("Code & calculations", "CLEAR", f"external repo linked (`{repo_url}`)")
        elif repro.get("command") or repro.get("data_inputs"):
            repro_check = ("Code & calculations", "CLEAR", "reproduction steps/inputs documented")
        else:
            repro_check = (
                "Code & calculations",
                "ADVISORY",
                "no `reproduce:` block — consider attaching scripts under `findings/code/<id>/` or linking `reproduce.repo`",
            )

        if viewer:
            if viewer not in VIEWER_REQUIRED_FIELDS:
                hard_errors.append(
                    f"`{rel}`: unknown `viewer: {viewer}` (valid: {', '.join(sorted(VIEWER_REQUIRED_FIELDS))}, or omit)"
                )
            else:
                missing = [k for k in VIEWER_REQUIRED_FIELDS[viewer] if vdata.get(k) is None and meta.get(k) is None]
                if viewer == "figure" and not (images.get("figure") or vdata.get("figure_image")):
                    missing.append("images.figure")
                if missing:
                    hard_errors.append(
                        f"`{rel}`: `viewer: {viewer}` requires field(s): {', '.join(missing)}"
                    )
                elif viewer == "solar-orbit":
                    problems = check_solar_orbit(vdata)
                    hard_errors.extend(f"`{rel}`: solar-orbit: {problem}" for problem in problems)
                    fields = [k for k in ("el", "orbits", "orbits_file", "dots") if vdata.get(k) is not None]
                    viewer_check = ("Viewer schema", "FAIL" if problems else "CLEAR",
                                    "solar-orbit: " + ", ".join(problems or fields))
                elif viewer == "sky-map":
                    problems = check_map(vdata.get("sky_map") or meta.get("sky_map"), "ra", "dec")
                    hard_errors.extend(f"`{rel}`: sky_map: {problem}" for problem in problems)
                    viewer_check = ("Viewer schema", "FAIL" if problems else "CLEAR", problems[0] if problems else "`viewer: sky-map` validated")
                elif viewer in ("data-plot", "graph"):
                    plot_obj = vdata.get("plot") or meta.get("plot")
                    series = plot_obj.get("series") if isinstance(plot_obj, dict) else None
                    if not isinstance(series, list) or not series or not any(
                        isinstance(s, dict) and isinstance(s.get("points"), list) and len(s["points"]) > 0
                        for s in series
                    ):
                        hard_errors.append(
                            f"`{rel}`: `viewer: {viewer}` requires real numeric points under `viewer_data.plot.series[*].points`"
                        )
                    else:
                        series_errors = check_plot_series(series, rel, "viewer_data.plot")
                        if series_errors:
                            hard_errors.extend(series_errors)
                            viewer_check = ("Viewer schema", "FAIL", "invalid plot series")
                        else:
                            n_pts = sum(len(s.get("points", [])) for s in series if isinstance(s, dict) and isinstance(s.get("points"), list))
                            viewer_check = ("Viewer schema", "CLEAR", f"`viewer: {viewer}` ({len(series)} series, {n_pts} real points)")
                            problems, note = check_chart_source(meta, plot_obj)
                            if problems:
                                hard_errors.extend(f"`{rel}`: {problem}" for problem in problems)
                                viewer_check = ("Viewer schema", "FAIL", problems[0])
                            elif note:
                                viewer_check = (*viewer_check[:2], f"{viewer_check[2]}, {note}")
                else:
                    viewer_check = ("Viewer schema", "CLEAR", f"`viewer: {viewer}` validated for `skydex.org/{meta.get('id')}`")

        bc = meta.get("batch_count")
        if bc is not None:
            if not isinstance(bc, int) or isinstance(bc, bool) or bc < 2:
                hard_errors.append(f"`{rel}`: `batch_count` must be an integer >= 2 (omit for single-object findings)")

        kc = meta.get("known_check") if isinstance(meta.get("known_check"), dict) else {}
        kc_date = str(kc.get("date") or "").strip()
        if kc_date and kc_date != "YYYY-MM-DD":
            if not ISO_DATE_RE.match(kc_date):
                hard_errors.append(f"`{rel}`: `known_check.date` (`{kc_date}`) must be `YYYY-MM-DD`")
            else:
                try:
                    parsed_d = dt.date.fromisoformat(kc_date)
                    if parsed_d > dt.date.today() + dt.timedelta(days=1):
                        hard_errors.append(f"`{rel}`: `known_check.date` (`{kc_date}`) is in the future")
                except ValueError:
                    hard_errors.append(f"`{rel}`: invalid `known_check.date` (`{kc_date}`)")

        ra, dec, mjd = extract_coords(meta)
        moving = is_moving_entry(meta)
        if catalog is None:
            catalog = load_all_findings(parse)
        others = [entry for entry in catalog if entry.path != target]
        tid = str(meta.get("id") or "").strip().lower()
        for other in others:
            oid = str(other.meta.get("id") or "").strip().lower()
            if tid and oid and tid == oid:
                orel = other.rel
                hard_errors.append(f"`{rel}`: duplicate `id: {meta.get('id')}` already exists in `{orel}`")
        dupes = check_internal_dupes(meta, others)

        rows: list[tuple[str, str, str]] = [
            ("Internal skydex dedup", "MATCH_FOUND" if dupes else "CLEAR", "; ".join(dupes) if dupes else f"0 matches across {len(others)} existing finding(s)"),
        ]
        if viewer_check is not None:
            rows.append(viewer_check)
        if repro_check is not None:
            rows.append(repro_check)
        if _uat is not None:
            rows.append(_uat.validate_uat_field(meta))

        # Advisory readability check (strictly non-blocking)
        body_words = len(body.split())
        readability_notes: list[str] = []
        if body_words > 900:
            readability_notes.append(
                f"body is {body_words} words (target ~250-500 words; move exhaustive tables/logs to findings/code/<id>/)"
            )
        if re.search(r"\bsha[-_ ]?256\b", body, re.IGNORECASE):
            readability_notes.append(
                "mentions SHA256 in body prose (file hashes are verified automatically; omit from narrative)"
            )
        if readability_notes:
            rows.append(("Readability (advisory)", "ADVISORY", "; ".join(readability_notes)))
        else:
            rows.append(("Readability (advisory)", "OK", f"{body_words} words"))

        # Verify any attached Rubin X-ADES-SIG signed PSV files under findings/code/<id>/ or reproduce.files
        if _ades_sig is not None:
            psv_candidates: list[pathlib.Path] = []
            seen_psv: set[pathlib.Path] = set()
            for cp in local_repro_paths:
                if cp.suffix.lower() == ".psv" and cp not in seen_psv:
                    seen_psv.add(cp)
                    psv_candidates.append(cp)
            code_dir = FINDINGS_DIR / "code" / str(meta.get("id") or p.stem)
            if code_dir.is_dir():
                for cp in sorted(code_dir.rglob("*.psv")):
                    rcp = cp.resolve()
                    if rcp.is_file() and rcp not in seen_psv:
                        seen_psv.add(rcp)
                        psv_candidates.append(rcp)
            for psv_p in psv_candidates:
                try:
                    raw_psv = psv_p.read_bytes()
                    if not _ades_sig.has_ades_sig(raw_psv):
                        continue
                    vres = _ades_sig.verify_psv_file(psv_p, allow_online=not args.offline)
                    vst = vres.get("status", "")
                    psv_rel = psv_p.relative_to(REPO_ROOT) if psv_p.is_relative_to(REPO_ROOT) else psv_p
                    if vst == "verified":
                        claims = ", ".join(vres.get("claims") or [])
                        rows.append(
                            (
                                "Rubin SARC signature",
                                "VERIFIED",
                                f"`{psv_p.name}` · key `{vres.get('key')}` ({vres.get('alg')}) · {claims} · {vres.get('signedAt')}",
                            )
                        )
                    elif vst == "invalid":
                        hard_errors.append(
                            f"`{psv_rel}`: invalid Rubin `X-ADES-SIG` signature ({vres.get('reason', 'verification failed')})"
                        )
                        rows.append(("Rubin SARC signature", "INVALID", f"`{psv_p.name}`: {vres.get('reason', '')}"))
                    else:
                        rows.append(("Rubin SARC signature", vst.upper(), f"`{psv_p.name}`: {vres.get('reason', '')}"))
                except Exception as exc:
                    hard_errors.append(f"`{psv_p.name}`: failed to inspect `X-ADES-SIG` signature ({exc})")

        sources_txt = " ".join(str(x).lower() for x in (kc.get("sources") or []))
        if dec is not None and dec < -30.0 and ("pan-starrs" in sources_txt or "ps1" in sources_txt) and "gaia" not in sources_txt:
            rows.append(("Sky coverage note", "WARN", f"Dec={dec:.2f}° is south of Pan-STARRS1 (−30°); pair with an all-sky check like Gaia DR3"))

        if args.offline:
            rows.append(("External catalogues", "SKIPPED", "offline mode"))
        elif ra is None or dec is None:
            rows.append(("External catalogues", "SKIPPED", "no point-source `coords` supplied (region / non-point finding)"))
        else:
            rows.extend(run_external_checks(ra, dec, mjd, moving, meta))

        md_lines.append(f"### `{rel}` (`id: {meta.get('id')}`, `kind: {meta.get('kind')}`, `sha256:{sha}…`)")
        md_lines.append("")
        md_lines.append("| Check | Result | Detail |")
        md_lines.append("| --- | --- | --- |")
        for cname, status, detail in rows:
            md_lines.append(f"| {cname} | **{status}** | {detail} |")
        md_lines.append("")
        if not args.offline and ra is not None and dec is not None:
            md_lines.append(
                "> **Scope note:** External checks above are advisory context only (never hard-fail CI). "
                "`HOST_CATALOGUED` means the host star is in the survey catalogue as expected, not that the claimed "
                "companion or phenomenon was already reported. Automated queries cover only the specific catalogues "
                "listed in this table (they do not exhaustively search full-text papers under alternate designations "
                "or unpublished survey queues); domain-specific checks belong in `known_check:`."
            )
            md_lines.append("")

    if hard_errors:
        md_lines.append("### Hard failures (must fix before merge)")
        for e in hard_errors:
            md_lines.append(f"- {e}")
        md_lines.append("")

    report = "\n".join(md_lines)
    print(report)
    if args.summary:
        summary_report = report
        if len(summary_report.encode("utf-8")) > 900000:
            note = "\n\n> Summary truncated to fit GitHub limit. Full report is in the job log."
            summary_report = summary_report.encode("utf-8")[: 900000 - len(note.encode("utf-8"))].decode("utf-8", errors="ignore") + note
        with open(args.summary, "a", encoding="utf-8") as f:
            f.write(summary_report + "\n")
    return 1 if hard_errors else 0


if __name__ == "__main__":
    sys.exit(main())
