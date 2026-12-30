"""Absolute G of a normal star of a given mass (Pecaut & Mamajek table)."""
import lit
def star(m):return (float(lit.np.interp(m,lit.MM,lit.GG)),)
