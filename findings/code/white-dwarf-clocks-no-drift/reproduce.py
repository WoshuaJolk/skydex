"""Recounts the numbers of this entry from clocks.csv and orbit-copies.csv (Python 3, nothing else needed). Only the 32 new clocks count;
the check star and the steady star are in the tables with their own role."""
import csv, os
H = os.path.dirname(os.path.abspath(__file__)); read = lambda n: [r for r in csv.DictReader(open(os.path.join(H, n), encoding="utf8")) if r["role"] == "new"]
new = read("clocks.csv"); ok = [r for r in new if r["smallest_bend_proven_cycles"]]; f = lambda rows, k: [float(r[k]) for r in rows]
print(f"new clocks opened: {len(new)}; drifts: {sum(r['drift'] == 'yes' for r in new)}; largest fitted bend {max(f(new, 'fitted_bend_cycles'))} cycles")
print(f"cycle lengths {min(f(new, 'cycle_min')):.1f} to {max(f(new, 'cycle_min')):.1f} min; time span {min(f(new, 'years'))} to {max(f(new, 'years'))} years")
s = f(ok, "smallest_bend_proven_cycles"); t = sorted(f(ok, "smallest_bend_proven_s"))
print(f"proven bend for {len(ok)}: {min(s)} to {max(s)} cycles, {t[0]:.0f} to {t[-1]:.0f} s, middle {t[len(t) // 2]:.0f} s; can't tell: {', '.join(r['name'] for r in new if r not in ok)}")
print(f"false finds: {sum(int(r['false_finds']) for r in new)} in {sum(int(r['steady_copies']) for r in new)} steady copies")
for i, size in enumerate(("0.5", "0.7", "1", "1.4", "2", "4")): print(f"planted steady drift, bend {size} cycles, caught: {sum(int(r['caught_of_15_at_bends_0.5_0.7_1_1.4_2_4'].split()[i]) for r in new)} of {15 * len(new)}")
orbits = read("orbit-copies.csv")
for size in ("0.5", "0.7", "1.0", "1.4", "2.0", "4.0"): q = [r for r in orbits if r["bend_cycles"] == size]; print(f"planted orbit of 16 to 40 years, bend {size} cycles, caught: {sum(int(r['caught']) for r in q)} of {sum(int(r['copies']) for r in q)}")
print("clocks with a period twice as long given or hinted at elsewhere:", sum(bool(r["longer_period_min"]) for r in new), "-", ", ".join(r["name"] for r in new if r["longer_period_min"]))
