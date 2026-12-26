# NGC 0857: shell-like vs separate diffuse patch morphology
Exploratory follow-up, 2026-12-26. Disjoint archival surveys show the feature (see prior DSS2 audit). The astrophysical question is whether the feature is a host-centred stellar shell or a separate diffuse object.

Use independent public cutouts: Legacy Survey DR10 r and DES DR1 r at 0.524″/pixel centred on the host (950×950), plus the previously retrieved 1997 DSS2-Red plate. See input manifest. DR10 and DES share DECam observations, not independent telescopes. DSS scanner response is not calibrated linear flux. Use native WCS to map into radial and tangential 3″ bins within ±54″ of feature centroid (host PA 115.214°, Rref 152.078″); compact/high-pass mask and equal 16″ stellar masks; require >60% valid native pixels per bin. No galaxy subtraction; fit identical affine or quadratic local nuisance background jointly. Per-image scaling by observed 5th–95th percentile span only.

Compare (1) host-centred circular shell radial split-normal profile with angular Gaussian envelope; (2) free-orientation local straight asymmetric split-normal patch, with no curvature about host; (3) a free low-index elliptical Sérsic with n in [0.14,4]. Fit two starts each using robust nonlinear least squares, and predict held-out 12″×12″ blocks in four checkerboard folds. Full-data fitted images are illustrative; metrics use held-out blocks only. Normalized RMSE is in per-image units; compare within image, not absolute between surveys.

| Dataset | N valid bins | Background | Host-centred shell | Straight asymmetric patch | Elliptical Sérsic |
|---|---:|---|---:|---:|---:|
| LS DR10 r | 940 | plane | .15675 | .15814 | .16643 |
| LS DR10 r | 940 | quadratic | .15644 | .15752 | .16714 |
| DES DR1 r | 979 | plane | .16103 | .16237 | .17374 |
| DES DR1 r | 979 | quadratic | .16149 | .16364 | .17408 |
| DSS2-Red | see JSON | plane | .2987 | .2978 | .3064 |
| DSS2-Red | see JSON | quadratic | .2990 | .2986 | .3065 |

Shell improves 5.8–7.3% over symmetric Sérsic for DECam datasets but only 0.7–1.3% over the flexible straight asymmetric patch (DSS slightly prefers straight). In both DECam coadds, full-data shell fit has inward width ~16–17″ and outward ~5″, consistent with an asymmetric brightness edge. Curvature is only marginally favoured, does not uniquely identify a host-centred tidal caustic.

This is an exploratory phenomenological comparison, not physically realistic models of all possible UDG or tidal morphologies. No PSF convolution, calibrated covariance or global model odds; folds may remain spatially correlated and source position was preselected. Modest predictive preference for shell-like morphology over a smooth symmetric Sérsic, but do not claim a unique tidal origin. The straight asymmetric patch can approximate a curved feature over a short arc; does not prove a separate galaxy. Independent deeper optical imaging and expert morphological assessment, ideally redshift or stellar kinematic measurement, remain scientifically valuable. No expert outreach or new observing time undertaken. AI-assisted computation.
