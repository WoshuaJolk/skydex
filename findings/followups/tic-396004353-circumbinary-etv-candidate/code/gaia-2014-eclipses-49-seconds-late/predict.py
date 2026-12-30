"""Eclipse times to come, in seconds against P 0.131531246 d, T0 BTJD 1601.385451; and the times seen by Gaia for the plot"""
from model import *
T=[4405,4770,5135,5500,5866];print('year 2027.0 to 2031.0')
for n,k,g,em in(('entry planet','p',False,0),('planet circle + parabola','pq',True,0),('ellipse 12 yr','p',True,.9),('circle 11 yr','p',True,0)):print('%-26s'%n,np.round(curve(np.array(T),fit(k,g,em)[1],k),1))
