import pandas as pd

d = pd.read_csv("audit.csv")
for i, q in enumerate([d.iloc[:9000], d.iloc[9000:]], 1):
    q.to_csv("audit%d.csv" % i, index=False)
