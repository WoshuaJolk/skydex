import pandas as pd
def load():
    s=pd.read_csv('stars.csv');return pd.concat([pd.read_csv(f'offsets_{k}.csv') for k in('a','b','mf','small')]).merge(s,on='star')
