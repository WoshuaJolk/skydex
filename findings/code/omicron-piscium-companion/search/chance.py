# how often would a chance match as good as this one appear? compares the real sky with the shifted sky
import pandas as pd,numpy as np
c=pd.read_csv('ctrl_eye.csv'); p=pd.read_csv('pass_eye.csv')
f=lambda d:(d.b_parallax/d.b_parallax_error>8)&(d.b_MG>13)&(d.plx>10)&(d.au<15000)&(d.dv<d.vesc)&(d.edv<.3)
print('naked-eye stars within 100 pc: faint partners inside 15,000 au, real sky',f(p).sum(),'shifted sky',f(c).sum())
t=pd.read_csv('t_eye.csv'); print('hosts within 100 pc',(t.plx>10).sum())
