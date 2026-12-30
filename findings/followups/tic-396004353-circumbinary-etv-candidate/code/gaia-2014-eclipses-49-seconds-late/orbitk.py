import numpy as np
def kep(M,e):
    M=np.mod(M,2*np.pi);E=M+e*np.sin(M)
    for _ in range(40):E=E-np.clip((E-e*np.sin(E)-M)/(1-e*np.cos(E)),-1,1)
    return 2*np.arctan2(np.sqrt(1+e)*np.sin(E/2),np.sqrt(1-e)*np.cos(E/2))
