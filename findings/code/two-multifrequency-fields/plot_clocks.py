"""Run beside companion.py to regenerate clocks.webp in the current directory."""
from companion import rows, cols, delay, years, err, B, mode, orbit, np
import matplotlib.pyplot as plt

r = next(x for x in rows('orbit_examples') if x['test']=='ref' and x['model']=='shared')
m1, m2 = cols([r], 'M1 M2').ravel()
def curve(t):
    return 499.00478*m2/(m1+m2)*orbit(r, t)[0]

shift = np.linalg.lstsq(B/err[:, None], (delay-curve(years))/err, rcond=None)[0]
adjusted = delay-B@shift
origin = 2000+(2460000-2451545)/365.25
grid = np.linspace(years.min()-.1, years.max()+.1, 600)
fig, axs = plt.subplots(2, 1, sharex=True, sharey=True, figsize=(8, 5.1), layout='constrained')
for j, (ax, name, col) in enumerate(zip(axs, ['20.87 min','22.54 min'], ['#006c81','#ac4324'])):
    use = mode==j+1
    ax.plot(origin+grid, curve(grid), color='#303f51', lw=1.8)
    ax.errorbar(origin+years[use], adjusted[use], yerr=err[use], fmt='o', capsize=2,
                color=col, ms=4.5, alpha=.9, lw=1)
    ax.text(.02,.89,name,transform=ax.transAxes,color=col,weight='bold',fontsize=12)
    ax.set_yticks([-200,-100,0,100,200])
    ax.grid(alpha=.15)
    ax.spines[['top','right']].set_visible(False)
axs[1].set_xlabel('Year')
fig.supylabel('Adjusted pulse delay (seconds)')
fig.suptitle('TIC 310631509   /   Two pulsations follow a common timing curve',fontsize=13,weight='bold')
fig.savefig('clocks.webp',dpi=200,pil_kwargs={'quality':94})

