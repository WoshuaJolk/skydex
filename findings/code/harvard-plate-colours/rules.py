"""The frozen rules (see PLAN.md). Nothing here may change after the freeze commit."""
import re
from plates import num

FIRST_CODE = "1896-06-16"      # earliest plate anywhere filed L1 or L2: before this, only blue plates
SCHEME = "1934-01-01"          # Harvard's plate-class scheme in force at both stations

# DASCH's own published break points between blue and yellow plates.
A_NOT, T_NOT = -0.53, -0.07    # APASS, ATLAS
A_BLUE, T_BLUE = -0.33, 0.10   # practice field: 99% of plates filed blue lie above these
A_RED, T_RED = -1.13, -0.70    # DASCH's break points between yellow and red (label only)

GRAMMAR = re.compile(r"^(ML|LM|GL|L|M|C|S|F|H)([gGiSs]*)([0-9])?([gGiSs]*)$")


def filed_as(cls, day):
    """What the recorded class says about colour.

    'blue' / 'yellow' / 'red' / 'special' for chart-type classes, 'none' if the class is
    blank, 'other' if it says nothing about colour (spectra, tests, mixed or older codes).
    """
    c = re.sub(r"[\s.]", "", cls or "")
    if not c:
        return "none"
    c = re.sub(r"(?i)var$", "", c)
    m = GRAMMAR.match(c)
    if not m:
        return "other"
    # C, S, F and H meant something else before the 1933-34 scheme (C1 in 1922 is a blue plate).
    if m.group(1) in "CSFH" and not (day and day >= SCHEME):
        return "other"
    return {None: "blue", "1": "yellow", "2": "red", "3": "special", "4": "special"}.get(m.group(3), "other")


def measured(apass, atlas):
    """'not blue', 'blue' or 'unclear' from DASCH's two colour terms (exactly 0 = failed fit)."""
    a, t = num(apass), num(atlas)
    if a != a or t != t or a == 0 or t == 0:
        return "unclear"
    if a < A_NOT and t < T_NOT:
        return "not blue"
    if a > A_BLUE and t > T_BLUE:
        return "blue"
    return "unclear"


def shade(apass, atlas):
    """Label for a 'not blue' plate: 'yellow', 'red' or 'yellow or red'."""
    a, t = num(apass), num(atlas)
    if a < A_RED and t < T_RED: return "red"
    if a > A_RED and t > T_RED: return "yellow"
    return "yellow or red"


# These cameras' names give the colour, so a blank class there hides nothing.
NAMED = {"dnb": "blue", "dsb": "blue", "dny": "yellow", "dsy": "yellow", "dnr": "red", "dsr": "red"}


def claim(filed, state, series):
    if filed == "blue" and state == "not blue": return "A"      # filed blue, is not
    if filed == "none" and state == "not blue" and series not in NAMED: return "B"   # colour never entered
    if filed in ("yellow", "red") and state == "blue": return "C"   # filed yellow/red, is blue
    return ""


def test():
    for cls, day, want in [("L", "1950-01-01", "blue"), ("Lg", "", "blue"), ("L1", "1915-01-01", "yellow"), ("L 1", "1915-01-01", "yellow"),
                           ("L2G", "1940-01-01", "red"), ("GL2", "1940-01-01", "red"), ("M L2", "1940-01-01", "red"), ("LG1", "1940-01-01", "yellow"),
                           ("L3g", "1940-01-01", "special"), ("L var.", "1930-01-01", "blue"), ("L. Var.", "1930-01-01", "blue"), ("Mi", "1930-01-01", "blue"),
                           ("", "", "none"), ("  ", "", "none"), ("C1", "1922-11-13", "other"), ("C1", "1940-01-01", "yellow"), ("C", "1910-01-01", "other"),
                           ("T1", "1908-12-06", "other"), ("L1+L", "1920-01-01", "other"), ("D", "1953-01-01", "other"), ("I", "1920-01-01", "other"),
                           ("Photometry", "1951-01-01", "other"), ("L0", "1940-01-01", "other"), ("W", "1940-01-01", "other"), ("MS", "1940-01-01", "blue")]:
        got = filed_as(cls, day); assert got == want, (cls, day, got, want)
    assert measured(-0.6, -0.2) == "not blue" and measured(0, 0.5) == "unclear" and measured(0.1, 0.7) == "blue"
    assert measured(-0.6, "") == "unclear" and measured(-0.6, 0.27) == "unclear" and measured(-0.33, 0.2) == "unclear"
    assert claim("none", "not blue", "dnr") == "" and claim("none", "not blue", "mc") == "B" and claim("blue", "not blue", "ac") == "A"
    assert claim("red", "blue", "kd") == "C" and claim("other", "not blue", "ac") == "" and claim("blue", "unclear", "ac") == ""
    print("rules: all checks pass")


if __name__ == "__main__":
    test()
