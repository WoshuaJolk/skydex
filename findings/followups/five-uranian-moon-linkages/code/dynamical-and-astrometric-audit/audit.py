#!/usr/bin/env python3
"""Independent astrometric and REBOUND IAS15 dynamical audit of five-uranian-moon-linkages.

Reads the parent finding's published files under findings/code/five-uranian-moon-linkages/
and the sibling outer_system_2025.json planetary state file (JD 2460676.5 TDB).

Dependencies: numpy, rebound==4.4.11 (for N-body integrations; CSV checks use stdlib only).
"""
import argparse
import csv
import json
import math
import re
from pathlib import Path

HERE = Path(__file__).resolve().parent
REPO_ROOT = HERE.parents[4]
PARENT_CODE = REPO_ROOT / "findings/code/five-uranian-moon-linkages"
SYSTEM_JSON = HERE / "outer_system_2025.json"

AU_KM = 149597870.7
OBLIQUITY = math.radians(23.4392911)
URANUS_A_MEAN_AU = 19.19126393
URANUS_A_PERI_AU = 18.286


def check_astrometry():
    print("=== M12C10 per-observation residuals (positions.csv) ===")
    pos_path = PARENT_CODE / "positions.csv"
    with pos_path.open(newline="", encoding="utf-8") as f:
        for r in csv.DictReader(f):
            if r["solution"] != "M12C10":
                continue
            print(
                f"  {r['utc']}  stn={r['stn']:>3s}  "
                f"sig=({float(r['e']):.2f},{float(r['n']):.2f})\"  "
                f"dE={float(r['find_orb_east_as']):+.3f}\"  "
                f"dN={float(r['find_orb_north_as']):+.3f}\"  "
                f"rad={float(r['find_orb_radial_as']):.3f}\""
            )

    print("\n=== M4 alternate 2021 pairings (comparisons.csv) ===")
    cmp_path = PARENT_CODE / "comparisons.csv"
    with cmp_path.open(newline="", encoding="utf-8") as f:
        for r in csv.DictReader(f):
            print(
                f"  {r['solution']:6s}  src={r['source_2021']:12s}  "
                f"role={r['role']:15s}  P={float(r['find_orb_period_d']):7.1f} d  "
                f"e={float(r['find_orb_e']):.3f}  i={float(r['find_orb_i_deg']):5.2f} deg  "
                f"RMS={float(r['find_orb_rms_as']):.4f}\""
            )


def parse_rel_state(name, subdir=None):
    base = PARENT_CODE / subdir if subdir else PARENT_CODE
    txt = (base / f"{name}-elements.txt").read_text(encoding="utf-8")
    ep = float(re.search(r"Epoch .*?JDT\s+([0-9.]+)", txt).group(1))
    m_rel = re.search(
        r"State vector relative to central body:\s*\n#\s*([0-9.eE+-]+)\s+([0-9.eE+-]+)\s+([0-9.eE+-]+)\s+AU"
        r"\s*\n#\s*([0-9.eE+-]+)\s+([0-9.eE+-]+)\s+([0-9.eE+-]+)\s+mAU/day",
        txt,
    )
    r_rel = [float(m_rel.group(k)) for k in (1, 2, 3)]
    v_rel = [float(m_rel.group(k)) * 1e-3 for k in (4, 5, 6)]
    return ep, r_rel, v_rel


def build_sim_2025(system, name, subdir=None):
    import rebound

    ep, r_rel, v_rel = parse_rel_state(name, subdir=subdir)
    sim = rebound.Simulation()
    sim.G = 86400**2 / AU_KM**3
    sim.integrator = "ias15"
    sim.ri_ias15.epsilon = 1e-9
    for body in system["bodies"]:
        x, y, z = body["pos"]
        vx, vy, vz = body["vel"]
        sim.add(m=body["gm"], x=x, y=y, z=z, vx=vx, vy=vy, vz=vz)
    sim.N_active = len(system["bodies"])
    host = [b["name"] for b in system["bodies"]].index("Uranus")
    sim.integrate(ep - system["epoch_jdtdb"])
    u = sim.particles[host]
    sim.add(
        rebound.Particle(
            x=u.x + r_rel[0],
            y=u.y + r_rel[1],
            z=u.z + r_rel[2],
            vx=u.vx + v_rel[0],
            vy=u.vy + v_rel[1],
            vz=u.vz + v_rel[2],
        )
    )
    sim.integrate(0.0)
    return sim, host


def audit_appendix(system, rh_mean, rh_peri, years=20000):
    import numpy as np

    print(f"\n=== Appendix tracks (M5 & M6), ±{years:,}-yr integration ===")
    ecl = np.array([0.0, -math.sin(OBLIQUITY), math.cos(OBLIQUITY)])
    for name in ("E5Y001", "F6Y076", "F6Y088"):
        for direction in (-1, 1):
            sim, host = build_sim_2025(system, name, subdir="appendix")
            mu = sim.G * sim.particles[host].m
            esc = None
            q_min, Q_max, e_max = 1e9, 0.0, 0.0
            i_min, i_max = 180.0, 0.0
            for yr in range(1, years + 1):
                sim.integrate(direction * yr * 365.25)
                u = sim.particles[host]
                m = sim.particles[-1]
                dr = np.array([m.x - u.x, m.y - u.y, m.z - u.z])
                dv = np.array([m.vx - u.vx, m.vy - u.vy, m.vz - u.vz])
                r = float(np.linalg.norm(dr))
                r_gm = r * AU_KM / 1e6
                inv_a = 2.0 / r - float(np.dot(dv, dv)) / mu
                h = np.cross(dr, dv)
                e = float(np.linalg.norm(np.cross(dv, h) / mu - dr / r))
                if inv_a <= 0.0 or e >= 1.0 or r_gm > rh_mean:
                    esc = (direction * yr, r_gm, e)
                    break
                a_gm = (1.0 / inv_a) * AU_KM / 1e6
                inc = math.degrees(math.acos(float(np.clip(np.dot(h / np.linalg.norm(h), ecl), -1.0, 1.0))))
                q_min = min(q_min, a_gm * (1.0 - e))
                Q_max = max(Q_max, a_gm * (1.0 + e))
                e_max = max(e_max, e)
                i_min = min(i_min, inc)
                i_max = max(i_max, inc)
            esc_str = f"{esc[0]:+d} yr (r={esc[1]:.1f} Gm, e={esc[2]:.3f})" if esc else "None"
            print(
                f"  {name:6s} dir={direction:+d}: esc={esc_str}  "
                f"q_min={q_min:.3f} Gm  Q_max={Q_max:.2f} Gm ({Q_max / rh_peri:.2f} R_H_peri)  "
                f"e_max={e_max:.4f}  i_ecl=[{i_min:.1f}, {i_max:.1f}] deg"
            )


def run_nbody(years=100000, emit_f2_plot=False, appendix_only=False):
    import numpy as np

    system = json.loads(SYSTEM_JSON.read_text(encoding="utf-8"))
    gm_sun = system["bodies"][0]["gm"]
    gm_ura = next(b["gm"] for b in system["bodies"] if b["name"] == "Uranus")
    rh_mean = URANUS_A_MEAN_AU * AU_KM / 1e6 * (gm_ura / (3.0 * gm_sun)) ** (1.0 / 3.0)
    rh_peri = URANUS_A_PERI_AU * AU_KM / 1e6 * (gm_ura / (3.0 * gm_sun)) ** (1.0 / 3.0)
    print(f"\n=== Uranus Hill radius ===")
    print(f"  mean R_H = {rh_mean:.2f} Gm, perihelion R_H = {rh_peri:.2f} Gm (half = {rh_peri / 2:.2f} Gm)")

    if appendix_only:
        audit_appendix(system, rh_mean, rh_peri)
        return

    print("\n=== F2Y058 (M2) escape trace from 2025-01-01 TDB (0.25-yr steps) ===")
    plot_points = []
    for direction in (-1, 1):
        sim, host = build_sim_2025(system, "F2Y058")
        mu = sim.G * sim.particles[host].m
        first_rh = first_unb = first_1au = None
        dir_pts = []
        for step in range(0, 5000 * 4 + 1):
            yr = direction * step / 4.0
            if step:
                sim.integrate(yr * 365.25)
            u = sim.particles[host]
            m = sim.particles[-1]
            dr = np.array([m.x - u.x, m.y - u.y, m.z - u.z])
            dv = np.array([m.vx - u.vx, m.vy - u.vy, m.vz - u.vz])
            r_au = float(np.linalg.norm(dr))
            r_gm = r_au * AU_KM / 1e6
            inv_a = 2.0 / r_au - float(np.dot(dv, dv)) / mu
            h = np.cross(dr, dv)
            e = float(np.linalg.norm(np.cross(dv, h) / mu - dr / r_au))
            if step % (20 if direction == -1 else 160) == 0 or (first_rh is None and r_gm > rh_mean):
                dir_pts.append([round(yr, 1), round(r_gm, 2)])
            if first_rh is None and r_gm > rh_mean:
                first_rh = (yr, r_gm, e)
            if first_unb is None and (inv_a <= 0.0 or e >= 1.0):
                first_unb = (yr, r_gm, e)
                dir_pts.append([round(yr, 1), round(r_gm, 2)])
            if first_1au is None and r_au > 1.0:
                first_1au = (yr, r_au, r_gm, e)
                dir_pts.append([round(yr, 1), round(r_gm, 2)])
                break
        if direction == -1:
            plot_points.extend(reversed(dir_pts))
        else:
            plot_points.extend(dir_pts[1:])
        print(
            f"  dir={direction:+d}: r>R_H at {first_rh[0]:+.2f} yr (r={first_rh[1]:.2f} Gm, e={first_rh[2]:.3f}) | "
            f"e>=1 at {first_unb[0]:+.2f} yr (r={first_unb[1]:.2f} Gm, e={first_unb[2]:.3f}) | "
            f"r>1 AU at {first_1au[0]:+.2f} yr (r={first_1au[2]:.2f} Gm, e={first_1au[3]:.3f})"
        )

    if emit_f2_plot:
        print("\n=== F2Y058 plot points [yr_from_2025, r_gm] ===")
        print(json.dumps(plot_points))

    print(f"\n=== {years:,}-yr forward integration (annual samples) ===")
    ecl = np.array([0.0, -math.sin(OBLIQUITY), math.cos(OBLIQUITY)])
    for name in ("M12C10", "F1Y074", "E3Y093", "F4Y026"):
        sim, host = build_sim_2025(system, name)
        mu = sim.G * sim.particles[host].m
        a_vals, e_vals, i_vals = [], [], []
        q_min, Q_max, e_max = 1e9, 0.0, 0.0
        i_min, i_max = 180.0, 0.0
        t_qmin = t_Qmax = 0
        for yr in range(years):
            if yr:
                sim.integrate(yr * 365.25)
            u = sim.particles[host]
            m = sim.particles[-1]
            dr = np.array([m.x - u.x, m.y - u.y, m.z - u.z])
            dv = np.array([m.vx - u.vx, m.vy - u.vy, m.vz - u.vz])
            r = float(np.linalg.norm(dr))
            a_au = 1.0 / (2.0 / r - float(np.dot(dv, dv)) / mu)
            h = np.cross(dr, dv)
            e = float(np.linalg.norm(np.cross(dv, h) / mu - dr / r))
            inc = math.degrees(math.acos(float(np.clip(np.dot(h / np.linalg.norm(h), ecl), -1.0, 1.0))))
            a_gm = a_au * AU_KM / 1e6
            q = a_gm * (1.0 - e)
            Q = a_gm * (1.0 + e)
            a_vals.append(a_gm)
            e_vals.append(e)
            i_vals.append(inc)
            if q < q_min:
                q_min, t_qmin = q, yr
            if Q > Q_max:
                Q_max, t_Qmax = Q, yr
            if e > e_max:
                e_max = e
            if inc < i_min:
                i_min = inc
            if inc > i_max:
                i_max = inc
        print(
            f"  {name:6s}: a_mean={np.mean(a_vals):.3f} Gm  e_mean={np.mean(e_vals):.4f}  e_max={e_max:.4f}  "
            f"q_min={q_min:.3f} Gm (yr {t_qmin})  Q_max={Q_max:.2f} Gm "
            f"({Q_max / rh_mean:.2f} R_H_mean, {Q_max / rh_peri:.2f} R_H_peri, yr {t_Qmax})  "
            f"i_ecl=[{i_min:.1f}, {i_max:.1f}] deg"
        )

    audit_appendix(system, rh_mean, rh_peri)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--years", type=int, default=100000, help="Forward integration span in years")
    parser.add_argument("--f2-plot", action="store_true", help="Print sampled F2Y058 distance series for plot YAML")
    parser.add_argument("--appendix-only", action="store_true", help="Run only ±20,000-yr appendix checks (M5 & M6)")
    parser.add_argument("--csv-only", action="store_true", help="Run only astrometry/comparison checks (no REBOUND)")
    args = parser.parse_args()
    check_astrometry()
    if not args.csv_only:
        run_nbody(years=args.years, emit_f2_plot=args.f2_plot, appendix_only=args.appendix_only)


if __name__ == "__main__":
    main()
