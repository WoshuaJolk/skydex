"""Summarize the replay-checked, rounded event rows from Experiment 5."""
import json
from pathlib import Path
from statistics import mean

data = json.loads(Path("experiments.json").read_text())["experiments"][4]["result"]["PDCSAP"]
events = data["events"]
cycles = events + data["rejected_cycle_sector_and_counts"]
print("Overlap, nominal >=80%, all cuts:", sum(e[4] > 0 for e in cycles),
      sum(e[4] >= 0.8 * 4.215 * 30 for e in cycles), len(events))
print("Rejected with overlap:", [e for e in cycles if e[4] and e not in events])
for omit in [None] + sorted({e[1] for e in events}):
    sample = [e for e in events if e[1] != omit]
    for offset in [-1, 1]:
        corrected = [e[8+offset]-e[8] for e in sample]
        original = [e[11+offset]-e[11] for e in sample]
        print("Omit", omit, "short" if offset < 0 else "long", "template, original, difference (ppm)",
              *(round(x, 2) for x in (mean(corrected), mean(original), mean(corrected)-mean(original))))
