# four-asteroids-comet-activity-hendrik

- `analyze.py`: prints the brightness change and the measurement of the light beside the core (standard library only).
- `pipeline/mpc_brightness.py`: MPC measurements reduced to absolute magnitude H (`mpc_brightness.csv`).
- `pipeline/images.csv`: the CFHT and ZTF images with predicted position and download address.
- `pipeline/tail_test.py`: downloads the cutouts, compares each object with stars of the same frames (`tail_result.csv`). `sigma_paN` is the excess in the 45-degree sector centred on position angle N.
- `pipeline/dust_directions.py`: where dust released at rest 15 to 200 days earlier should appear (`dust_directions.txt`; beta is the ratio of radiation pressure to gravity).
