"""Check this result yourself. Needs Python 3.9+ and `requests`.

  python check.py                  recompute the main numbers in the write-up from the attached tables, and test
                                   every row against the rules. This does not download anything; the next two do
  python check.py ac16770 md18972  ask Harvard about these plates now: filed colour, colour from the stars, envelope
  python check.py --random 10      the same for ten plates drawn from the correction table
"""
import csv, json, random, re, sys
from collections import Counter
from plates import *
from rules import *

T = lambda name: list(csv.DictReader(open(DERIVED / name, encoding="utf-8")))


def share(rows, says):
    k = sum(r["says"] == says for r in rows); return f"{k} of {len(rows)} ({k / len(rows):.0%})"


def recompute():
    good, bad, early, env, star = T("corrections.csv"), T("disputed.csv"), T("early_codes.csv"), T("envelopes.csv"), T("star_check.csv")
    flagged = good + bad
    for r in flagged + early:                            # does every row really meet the frozen rules?
        f = filed_as(r["recorded_class"], r["date"]); m = measured(r["apass_term"], r["atlas_term"])
        assert f == r["recorded_colour"] and claim(f, m, split_id(r["plate"])[0]) == r["claim"], r["plate"]
    assert len({r["plate"] for r in flagged + early}) == len(flagged + early) and all(r["claim"] == "C" and r["date"] < "1910" for r in early) and not any(r["claim"] == "C" and r["date"] < "1910" for r in flagged)
    print(f"{len(flagged + early)} flagged plates, each listed once; all meet the rules in rules.py")
    print(f"{len(early)} of them are from 1896 to 1906, long before the first run of yellow plates (1910): listed apart, not counted below")
    says = {r["plate"]: (r["says"], r["class_written"]) for r in env}; fits = {r["plate"]: r for r in star}
    for r in flagged:                                    # does every status follow from the envelope and the second measurement, by one rule for all?
        p, stars_blue = r["plate"], r["claim"] == "C"; said, cls = says.get(p, ("no photo", ""))
        blue = said in ("blue code", "blue", "ultraviolet"); other = said == "not blue"
        backs, denies = (blue, other) if stars_blue else (other or (said == "other colour" and "3" in cls), blue)     # class 3 is "other than the 3 standard colors"
        second = fits[p]["says"] if p in fits else ""; denies = denies or second == ("not blue" if stars_blue else "blue")
        assert r["status"] == ("disputed" if denies else "confirmed" if backs else "provisional"), p
        assert r["star_check"].partition(" ")[2] == (second if p in fits and fits[p]["k"] else "") and (p in fits or r["status"] == "confirmed"), p     # without support from the envelope: measured again
        named = re.match("the envelope says (yellow|red)", r["uncertainty"])     # the proposed colour: the one the envelope names, or else the one the stars show
        assert "ultra" in r["corrected_colour"] and stars_blue or r["corrected_colour"] == (named.group(1) if named else r["stars_colour"]), p
    print("every status follows from the envelope and the second measurement; every provisional or disputed plate was measured again")
    names = {"A": "filed blue, stars say yellow or red", "B": "no colour on file, stars say yellow or red", "C": "filed yellow or red, stars say blue"}
    for c, text in names.items(): print(f"  {c}  {text}: {dict(Counter(r['status'] for r in flagged if r['claim'] == c))}")
    print("  all:", dict(Counter(r["status"] for r in flagged)))
    print("What the confirmed rows rest on:")
    for (c, k), n in sorted(Counter((r["claim"], r["uncertainty"]) for r in good if r["status"] == "confirmed").items(), key=lambda t: (t[0][0], -t[1])): print(f"  {c}  {n:5d}  {k}")

    print("\nEnvelopes that say 'not blue' (read without knowing which plates were flagged)")
    pick = lambda g, how=None: [r for r in env if r["group"] == g and how in (None, r["reading"]) and r["says"] != "other plate"]     # the photo shows this plate's own envelope
    for g in ("claim A", "claim B", "control, filed and measured blue"):
        print(f"  {g:34s} {share(pick(g), 'not blue'):22s} first sample {share(pick(g, 'first sample'), 'not blue')}")
    print("Envelopes that do not repeat the yellow or red on file")
    for g in ("claim C", "control, filed and measured yellow"):
        v = pick(g); k = sum(r["says"] in ("nothing", "blue code", "blue", "ultraviolet") for r in v); print(f"  {g:34s} {k} of {len(v)} ({k / len(v):.0%})")

    print("\nColour measured again from raw star brightnesses")
    for g in dict.fromkeys(r["group"] for r in star): print(f"  {g:36s}", dict(Counter(r["says"] for r in star if r["group"] == g)))
    few = Counter((r["group"], r["leans"]) for r in star if r["says"] == "uncertain" and int(r["stars"]) < 100 and r["leans"] != "uncertain")
    print("  With only 40 to 99 stars a plate counts as uncertain; those lean:", {f"{g}, {k}": n for (g, k), n in few.items()})

    b = T("batches.csv")
    for c in "AC": v = [r for r in b if r["claim"] == c]; print(f"Batches, claim {c}: {len(v)} hold {sum(int(r['flagged']) for r in v)} of {sum(r['claim'] == c for r in flagged)} flagged plates")

    ok = set()
    for r in T("passed.csv"):
        for a, b in re.findall(r"(\d+)(?:-(\d+))?", r["plate_numbers"]): ok |= {f"{r['camera']}{n:05d}" for n in range(int(a), int(b or a) + 1)}
    assert len(ok) == sum(int(r["plates"]) for r in T("passed.csv")) and not ok & {r["plate"] for r in flagged + early}
    print(f"{len(ok)} plates passed; none of them is also in a table of flagged plates")
    ac = Counter(r["filed_and_measured"] for r in T("chart_ac.csv")); print("Chart, AC camera October 1912 to 1919:", dict(ac))
    print("\nTo check plates against Harvard's service: python check.py ac16770 md18972")


def live(plates):
    import requests
    known = {r["plate"]: r for r in T("corrections.csv") + T("disputed.csv") + T("early_codes.csv")}
    for p in plates:
        reply = requests.get(f"{API}/plates", params={"ids": p}, headers=UA, timeout=90); reply.raise_for_status()
        d = reply.json()["results"].get(p, {}).get("data")
        if not d: print(f"{p}: Harvard has no such plate"); continue
        row = None
        for e in (d.get("exposures") or []) + (d.get("catalog_exposures") or []):
            r = requests.post(f"{API}/dasch/dr7/queryexps", json={"ra_deg": e["ctr_ra"], "dec_deg": e["ctr_dec"]}, headers=UA, timeout=100); r.raise_for_status()
            row = next((x for x in csv.DictReader(r.json()) if row_plate(x) == p and x["medianColortermApass"] and x["medianColortermAtlas"]), None)
            if row: break
        cls = d.get("class") or ""; day = ((d.get("exposures") or d.get("catalog_exposures") or [{}])[0].get("datetime") or "")[:10]
        print(f"{p}, taken {day or '?'}\n  filed today as   {cls or '(blank)'} = {filed_as(cls, day)}")
        if row:
            a, t = row["medianColortermApass"], row["medianColortermAtlas"]; m = measured(a, t)
            print(f"  the stars say    {m}{': ' + shade(a, t) if m == 'not blue' else ''}   (colour terms {num(a):.2f} and {num(t):.2f})")
        else: print("  the stars say    nothing: no colour measured for this plate")
        k = known.get(p)
        if k: print(f"  our tables       {k['recorded_colour']} -> {k['corrected_colour']}, {k['status']}; envelope: {' / '.join(x for x in (k['envelope_class'], k['envelope_words']) if x) or 'no colour written'}")
        else: print("  our tables       not flagged")
        print(f"  see the envelope https://starglass.cfa.harvard.edu/plate/{p}\n")


if __name__ == "__main__":
    a = sys.argv[1:]
    if not a: recompute()
    elif a[0] == "--random": live(random.sample([r["plate"] for r in T("corrections.csv") if r["status"] == "confirmed"], int(a[1]) if len(a) > 1 else 5))
    else: live([f"{s}{n:05d}" for s, n in (split_id(x.lower().replace(" ", "")) for x in a)])
