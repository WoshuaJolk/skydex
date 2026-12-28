"""Recreate the integrations from the archived osculating elements and DE440s state."""
from pathlib import Path
import numpy as np
import pandas as pd
HERE=Path(__file__).resolve().parent
P=pd.read_csv(HERE/'DE440.csv',float_precision='round_trip')
GM=P.GM.to_numpy()
PLANETS=P.iloc[:,2:].to_numpy()
OB=np.deg2rad(84381.448/3600)
ROT=np.array([[1,0,0],[0,np.cos(OB),np.sin(OB)],[0,-np.sin(OB),np.cos(OB)]])
def ecliptic(v):
    return (v.reshape(-1,3)@ROT.T).reshape(v.shape)
def start(d):
    M,w,O,i=np.deg2rad(d[['M','w','Om','inc']].to_numpy().T)
    a,e=d.a.to_numpy(),d.e.to_numpy()
    M=(M+np.pi)%(2*np.pi)-np.pi
    E=np.where(M>0,np.pi,-np.pi)
    for _ in range(20):
        E-=(E-e*np.sin(E)-M)/(1-e*np.cos(E))
    c,s=np.cos,np.sin
    X=np.column_stack([c(w)*c(O)-s(w)*s(O)*c(i),c(w)*s(O)+s(w)*c(O)*c(i),s(w)*s(i)])
    Y=np.column_stack([-s(w)*c(O)-c(w)*s(O)*c(i),-s(w)*s(O)+c(w)*c(O)*c(i),c(w)*s(i)])
    x=(a*(c(E)-e))[:,None]*X+(a*np.sqrt(1-e*e)*s(E))[:,None]*Y
    v=np.sqrt(GM[0]/a)[:,None]*(-s(E)[:,None]*X+(np.sqrt(1-e*e)*c(E))[:,None]*Y)/(1-e*c(E))[:,None]
    return np.hstack([x,v])+ecliptic(PLANETS[0])
