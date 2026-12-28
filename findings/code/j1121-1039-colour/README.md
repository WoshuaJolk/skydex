# Gaia DR4 3915674026806527616

Using independent Gaia observations of J1121+1039 (Gaia DR4 3915674026806527616), we recover a 117.41-minute signal listed for a candidate that failed the C012 selection cuts. Each of three ZTF filters recovers the cycle separately. The red and green peaks fall nearly half a cycle apart.

Run python check.py for the numerical results and python plot.py for preview.webp. Python 3 with numpy, scipy, astropy, matplotlib and pillow is sufficient for the offline analysis. All paths are relative to the scripts.

Gaia G times are JD(TCB) minus 2455197.5, with relative fluxes and errors in percent. The weighted Gaia peak is fitted independently in check.py. The supplied folding frequency corresponds to 117.4054584 min. ZTF magnitudes and errors are in mag. The shared phase origin for ZTF is HJD 2458500. MJD sets the observing intervals. Bins show medians and the ZTF fits use all individual measurements. XP is the GaiaXPy-calibrated mean spectrum in 10^-18 W m^-2 nm^-1 with marginal errors. The fourth column is unused.

The weighted year test fits the sinusoid on the training years. It allows per-object offsets in the test data and includes groups with at least three points. C012 c012_candidates_master.csv records a BLS period of 0.08153220480724137 d and FAILED_VETTING_GATE. This flag describes selection for that search. The red and green peak offset is signed and wrapped to half a cycle.

Xinghang Yu, Tianjin University. Credit to ESA Gaia / DPAC and ZTF. Survey links are in the finding.
