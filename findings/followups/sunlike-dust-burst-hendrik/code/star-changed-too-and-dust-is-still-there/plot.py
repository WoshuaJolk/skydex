"""Plot data"""
import json,pandas as pd,numpy as np
v=pd.read_csv('neo_visits.csv');a=json.load(open('asas.json'));m=np.median([x[1] for x in a['g']]);r=json.load(open('left.json'))['0'];e=[x[5] for x in r if x[0]>4]
json.dump(dict(w2=[[round(y,2),round(100*f/1.1605,1)] for y,f in zip(v.year,v.f2)],V=[[x[0],round(100*(x[1]-1),2)] for x in a['V']],g=[[x[0],round(100*(x[1]-1),2)] for x in a['g']]),open('plot.json','w'))
print(np.mean(e))
