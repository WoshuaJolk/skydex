# HD 18195 • A numerical follow-up

The experiment concerns a hypothetical third point mass in the **model** of HD 18195. The launch parameters come from the [parent experiment, release v1.0.2](https://doi.org/10.5281/zenodo.25211103), specifically [the control attributed to Shane Ross](https://github.com/rpinho/gaia-dr4-switching-orbits/blob/3b2e517/scripts/21_hd18195_ross_cycler_A12.py). See also [Ross and Roberts-Tsoukkas on cycler orbits](https://doi.org/10.1103/6jy8-bls1). No new astronomical observations enter the calculation.

## Reproduction

From this directory, with Python 3.12 in an isolated environment, run

```
python -m pip install numpy==2.5.5 scipy==1.18.1 numba==0.68.1 rebound==5.2.5 matplotlib==3.11.2 pillow==13.0.0
python run.py
```

The full run writes six CSV tables beside the code and a figure in the associated assets directory. It takes several minutes on one core. Select `--stage family` to regenerate both input cases and the convergence grid. Use `--stage check` for the reduced return maps, `--stage trials` for the long integrations, and `--stage plot` for the figure. All inputs are embedded. The study is exploratory. Mass grids, perturbations and diagnostics were chosen after pilot runs. Expect small numerical differences across platforms and potentially different late outcomes on unstable trajectories.

## Launch and continuation

Use G = M_A + M_B = a = 1, with a the initial osculating binary semimajor axis. Star B has mass fraction μ. The planet has mass 1.96 × 10⁻⁶ m in these units, adopting the parent's Earth-mass scale. At the initial stellar pericentre D = 1 − e and V = √((1 + e)/D). In the stellar barycentric frame the planet starts at (D x, 0) with velocity (0, V (x + yd)), where yd is dy/df in rotating, separation-scaled coordinates at stellar true anomaly f = 0. The reference time unit is 101.363 days / 2π.

- `family.csv` follows the original Ross seed for μ = 0.175379, e = 0.08912617510407744.
- `alternate.csv` follows the same family with a second mass grid and different tolerances.
- `rounded.csv` uses the parent's second parameter pair μ = 0.1754, e = 0.0892 and refines its approximate zero-mass launch. This illustrates sensitivity to the input. It is not an observational confidence interval.

For each mass, `family.py` holds the stellar initial elements fixed and solves for x, yd and half the cycle time. At that time both position vectors must be collinear and both relative velocities perpendicular to the stellar axis. Time reflection then gives a return up to a rotation, tested with a separate full-period integration. The sampled family may have other branches. Winding is the sum of signed angular increments in the rotating frame divided by 2π. The two stars execute just over two inertial turns per repeat in the finite-mass examples because the line of apsides advances.

## Linear response

DOP853 integrates the Jacobi equations and their derivatives. [REBOUND IAS15](https://doi.org/10.1093/mnras/stu2164) independently integrates the Cartesian equations and [variations](https://doi.org/10.1093/mnras/stw644). For each method undo the full orbit's in-plane rotation on the endpoint positions, velocities and their derivative matrix. Closure is the maximum absolute state residual in these dimensionless coordinates.

After eliminating translation, the eight-dimensional planar return map T has four trivial unit multipliers from time evolution and rotation. The other two reciprocal pairs each give an index k = λ + 1/λ. Their sum is tr(T) − 4, their sum of squares is tr(T²), and k1 denotes the larger index. A real k1 above 2 implies a growing perturbation. For the normal block, subtract the two rigid-tilt multipliers' contribution 2 cos(rotation) from its trace. The numerical spectral radius rho of the unreduced planar matrix can differ slightly from 1 near a repeated unit multiplier.

An independent fixed-angular-momentum calculation uses a rotating basis on the stellar axis, a section of zero binary radial velocity and a fixed-energy tangent chart. `audit.py` uses complex-step derivatives to compute four nontrivial planar multipliers on the section, at selected reference launch states (`reduced.csv`). `check_other.py` independently corrects and checks the second set (`reduced_other.csv`). A change of sign of k1 − 2 between adjacent samples brackets a local transition under continuous continuation. No global limit on possible switching orbits follows.

## Counted repeats

`trials.csv` compares unchanged and adjusted launch states for the Ross inputs, plus selected kicks to the planet's initial velocity relative to A. The tilt rotates this velocity around AB, and dv is a fractional speed change. Each trial uses [IAS15](https://doi.org/10.1093/mnras/stu2164). The more stringent epsilon reruns are a subset.

Project onto the initial stellar plane and continuously align AB with the positive x axis, scaling A to 0 and B to 1. Track signed crossings of the two upward rays using each accepted timestep. The seed spells ABBBBAA, with all rays crossed in the positive sense. Count whole intervals from the first A of one group to the first A of the next, requiring the same sequence and a duration within 10% of 4π. Extra cancelling crossings can break this deliberately strict test even if net winding is unchanged. Small tilt tests use this same projection.

- The `reason` field records the first failure or stop. A later excursion is a separate diagnostic. A mismatch alone says nothing about escape.
- Guards end a run beyond five semimajor axes from the total barycentre or closer than 0.001 a to either star. These are computational cutoffs. The model omits stellar radii, tides, dissipation and relativistic effects.
- Distances are sampled at accepted steps. A zero in `first_lt_0p01a` means no sampled separation below 0.01 a. `max_period_error` is the maximum fractional deviation over counted intervals. Energy is checked every 20 counted intervals and at the end. Angular momentum is compared at the end.
- Passing 1,000 intervals tests a finite duration. It does not imply linear or long-term stability.
