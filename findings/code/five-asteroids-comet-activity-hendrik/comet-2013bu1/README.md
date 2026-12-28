# 2013-bu1-comet-activity-hendrik

- `analyze.py`: prints the brightness change and the tail measurement (standard library only).
- `pipeline/mpc_brightness.py`: MPC measurements reduced to absolute magnitude H (`mpc_brightness.csv`).
- `pipeline/ztf_images.csv`: the 86 ZTF images with predicted position and the direction away from the Sun.
- `pipeline/tail_stack.py`: downloads the cutouts, compares the object with stars of the same frames (`tail_result.csv`). `sigma_paN` is the excess in the 45-degree sector centred on position angle N.
- `pipeline/dust_directions.py`: where dust released at rest 15 to 200 days earlier should appear (`dust_directions.txt`; beta is the ratio of radiation pressure to gravity).
