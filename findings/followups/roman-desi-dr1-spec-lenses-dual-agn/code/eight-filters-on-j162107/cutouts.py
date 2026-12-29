"""Display three median grids, north up, east left, on the same intensity scale."""
import numpy as np
import matplotlib.pyplot as plt
from matplotlib.colors import AsinhNorm
from pathlib import Path

if __name__=='__main__':
    root=Path(__file__).resolve().parent
    for band in ('f106','f158','f184'):
        grid=np.loadtxt(root/(band+'.csv'),delimiter=',')
        assert grid.shape==(101,101) and np.isfinite(grid).all()
        scale=AsinhNorm(linear_width=3900,vmin=-2400,vmax=155000)
        plt.imsave(band+'.png',plt.get_cmap('magma')(scale(grid[::-1,::-1])))
