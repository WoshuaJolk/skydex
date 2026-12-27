"""Counts from two attached tables. usage: uv run --with pandas,numpy python plate_check.py
plate_check.csv: 44 Miras whose old catalogue period is more than 10% off today's (among them EL Ara, V0345 Sgr and the two steady stars): how many already had today's period on Harvard plates?
fake_test.csv: artificial light curves on the plate nights of 40 other Miras: does the window fit return the change that was put in?"""
import pandas as pd,numpy as np
d=pd.read_csv('plate_check.csv'); r=abs(np.log(d.plate_median/d.modern)); print(len(d),'stars;',(r<.05).sum(),'within 5% of the modern period on the plates;',(r<.03).sum(),'within 3%; the others:'); print(d[r>=.05].to_string(index=False))
f=pd.read_csv('fake_test.csv'); e=(f.measured_change_pct-f.planted_change_pct).abs(); s=f.planted_change_pct==0; print(f"{s.sum()} steady fakes: largest apparent change {e[s].max():.1f}%; {(~s).sum()} fakes changing by {f.planted_change_pct[~s].abs().min():.0f} to {f.planted_change_pct[~s].abs().max():.0f}%: median error {e[~s].median():.1f} points, largest {e[~s].max():.1f}")
