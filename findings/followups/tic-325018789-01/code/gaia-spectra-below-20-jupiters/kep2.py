"""Velocity shape of an orbit with a known transit time (circular or oval)"""
import numpy as np
def basis(t,T0,P,ec,om):
    f=np.pi/2-om;E=2*np.arctan(np.sqrt((1-ec)/(1+ec))*np.tan(f/2));m0=E-ec*np.sin(E);m=((2*np.pi*(t-T0)/P+m0+np.pi)%(2*np.pi))-np.pi;E=m+ec*np.sin(m)
    for _ in range(40):E=E-(E-ec*np.sin(E)-m)/(1-ec*np.cos(E))
    nu=2*np.arctan2(np.sqrt(1+ec)*np.sin(E/2),np.sqrt(1-ec)*np.cos(E/2));return np.cos(nu+om)+ec*np.cos(om)
